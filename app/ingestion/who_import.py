"""Transform the reviewed WHO handoff package into normalized documents.

Reads the validated package plus the approver decision sheet, builds one
normalized document per approved URL and cancer pair with one section per
approved fact, loads them through the shared refresh path, and writes
per-fact provenance rows. Undecided pages become metadata only documents.
Rejected pages are skipped. Nothing here marks any record publishable.
"""
import csv
import hashlib
import json
import re
from datetime import datetime

from app.core.constants import PublicationStatus, ThirdPartyPermissionStatus
from app.core.who_record_rights import WHO_APPROVED, WHO_REVIEW_MODE
from app.ingestion.history import invalidate_consensus, lock_source, next_version_number
from app.ingestion.refresh import refresh_document
from app.ingestion.who_validate import load_package
from app.models import (Cancer, ContentRecord, ContentSource, ContentVersion,
                        SourceDocument, WhoFactProvenance)
from app.sources.base import NormalizedDocument, NormalizedSection
from app.normalization.hash import compute_content_hash

SOURCE_ID = "who-global"
AUDIENCE = "general_public"
APPROVE = "APPROVE_SUMMARIES"
METADATA = "METADATA_ONLY"
REJECT = "REJECT"
DECISIONS = {APPROVE, METADATA, REJECT, ""}
DENOM_RE = re.compile(r"\(denominator: ([^)]+)\)")


def normalize_decision(value):
    """Accept human written variants of the three decision values."""
    cleaned = re.sub(r"[\s\-]+", "_", (value or "").strip().upper())
    if cleaned in ("APPROVED", "APPROVE"):
        return APPROVE
    if cleaned in ("METADATA", "METADATA_ONLY"):
        return METADATA
    if cleaned in ("REJECTED", "REJECT"):
        return REJECT
    if cleaned == "":
        return ""
    raise ValueError("unknown decision %r" % value)


def load_decisions(path):
    """Read the decision sheet keyed by canonical URL."""
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    decisions = {}
    for row in rows:
        try:
            row["decision"] = normalize_decision(row.get("decision"))
        except ValueError:
            raise ValueError("unknown decision %r for %s"
                             % (row.get("decision"),
                                row.get("canonical_url")))
        decisions[row["canonical_url"]] = row
    return decisions


def load_withdrawal_decisions(path):
    """Read a decision sheet for withdrawal without collapsing conflicts.

    Unlike load_decisions (whose last-row-wins behaviour for ordinary
    imports is unchanged), withdrawal refuses a canonical URL carrying
    two different decisions, in either order, and refuses blank targets.
    Identical duplicate rows deduplicate to one entry. Errors name the
    URL and the 1-based sheet row numbers only; no other sheet fields
    are reported.
    """
    with open(path, encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    decisions, seen = {}, {}
    for offset, row in enumerate(rows):
        line = offset + 2  # header occupies row 1
        url = (row.get("canonical_url") or "").strip()
        if not url:
            raise ValueError(
                "Refusing WHO withdrawal: blank canonical_url at row "
                "%d. Supply an explicit target for every row; no "
                "changes were made." % line)
        try:
            row["decision"] = normalize_decision(row.get("decision"))
        except ValueError:
            raise ValueError(
                "Refusing WHO withdrawal: unknown decision at row %d "
                "for %s. No changes were made." % (line, url))
        if url in seen:
            first_line, first_decision = seen[url]
            if first_decision != row["decision"]:
                raise ValueError(
                    "Conflicting decisions for %s at rows %d and %d. "
                    "Resolve the sheet to one decision per target; no "
                    "changes were made." % (url, first_line, line))
            continue  # identical duplicate
        seen[url] = (line, row["decision"])
        decisions[url] = row
    return decisions


def _slugify(text, fallback):
    base = re.sub(r"[^a-z0-9]+", "-", (text or "").lower()).strip("-")
    return base[:44] or fallback


def page_namespace(url):
    """Short stable page slug from a URL for namespaced identity keys."""
    tail = (url or "").rstrip("/").rsplit("/", 1)[-1].split("?", 1)[0]
    return _slugify(tail, "page")[:24]


def fact_key(heading, category, namespace, used):
    """Deterministic unique subcategory key, namespaced per page."""
    stem = ("%s-%s" % (namespace, _slugify(heading, category)[:24]))[:51]
    seq = 1
    while True:
        key = "%s-%02d" % (stem, seq)
        if key not in used:
            used.add(key)
            return key
        seq += 1


def enrich_content(fact):
    """Compose stand alone record content from fact plus context."""
    parts = [fact["fact_text"]]
    context = []
    if fact.get("reference_period"):
        context.append("Reference period: %s" % fact["reference_period"])
    if fact.get("geography"):
        context.append("Geography: %s" % fact["geography"])
    if fact.get("population"):
        context.append("Population: %s" % fact["population"])
    if context:
        parts.append("[%s]" % "; ".join(context))
    if fact.get("limitations"):
        parts.append("Limitation: %s" % fact["limitations"])
    return " ".join(parts)


def extract_denominator(fact_text):
    """Recover the denominator folded into the fact text at rebuild."""
    match = DENOM_RE.search(fact_text or "")
    return match.group(1) if match else None


def _parse_date(value):
    value = (value or "").strip()
    if not value:
        return None
    for pattern in ("%Y-%m-%d", "%m/%d/%Y", "%m/%d/%y"):
        try:
            return datetime.strptime(value[:10], pattern)
        except ValueError:
            continue
    raise ValueError("unparseable date %r (use YYYY-MM-DD)" % value)


def build_documents(pkg, decisions):
    """Build normalized documents for approved facts.

    Returns (documents, provenance, metadata_pairs, skipped, warnings)
    where provenance maps (doc_index, identity) to provenance payloads.
    """
    pages_by_pair = {(r["cancer_id"], r["canonical_url"]): r
                     for r in pkg["pages"]}
    facts_by_pair = {}
    for fact in pkg["facts"]:
        if not fact.get("source_url"):
            continue
        facts_by_pair.setdefault((fact["cancer_id"], fact["source_url"]),
                                 []).append(fact)
    cancers = {}
    for row in pkg["pages"]:
        cancers[row["cancer_id"]] = (row["cancer_slug"], row["cancer_name"])

    documents, provenance = [], {}
    metadata_pairs, skipped, warnings = [], [], []
    for (cid, url), facts in sorted(facts_by_pair.items()):
        page = pages_by_pair.get((cid, url))
        if page is None or page["relevance_class"] == "not_relevant":
            skipped.append((cid, url, "outside qualifying checks"))
            continue
        sheet = decisions.get(url, {})
        decision = (sheet.get("decision") or "").strip()
        if decision == REJECT:
            skipped.append((cid, url, "rejected by approver"))
            continue
        if decision != APPROVE:
            metadata_pairs.append((cid, url))
            continue
        if not (sheet.get("reviewer") or "").strip() or not (
                sheet.get("reviewed_at") or "").strip():
            warnings.append("%s %s approval unsigned; metadata only"
                            % (cid, url))
            metadata_pairs.append((cid, url))
            continue
        slug, name = cancers[cid]
        namespace = page_namespace(url)
        used, sections, payloads = set(), [], []
        for fact in facts:
            heading = fact["heading_path"] or fact["source_locator"] or ""
            key = fact_key(heading, fact["category"], namespace, used)
            sections.append(NormalizedSection(
                category=fact["category"],
                content=enrich_content(fact),
                subcategory=key,
                audience=AUDIENCE,
                disagreement_status="CONSISTENT",
                quote_snippet=None,
                source_url=url,
                source_locator=heading or None))
            payloads.append(((fact["category"], key, AUDIENCE), {
                "heading_path": fact["heading_path"],
                "source_locator": fact["source_locator"],
                "match_locations": page["match_locations"],
                "geography": fact["geography"],
                "population": fact["population"],
                "reference_period": fact["reference_period"],
                "units": fact["units"],
                "denominator": extract_denominator(fact["fact_text"]),
                "limitations": fact["limitations"],
                "rights_review_status": fact["rights_review_status"],
                "retrieved_at_utc": fact["retrieved_at_utc"]}))
        digest = hashlib.sha256(json.dumps(
            [[s.category, s.subcategory, s.content] for s in sections],
            ensure_ascii=False).encode("utf-8")).hexdigest()
        index = len(documents)
        documents.append(NormalizedDocument(
            source_id=SOURCE_ID, original_url=url, canonical_url=url,
            title=page["page_title"] or url, cancer_slug=slug,
            source_cancer_name=name, language="en", country_code="GLOBAL",
            jurisdiction_scope="GLOBAL", content_hash=digest, sections=sections,
            published_at=_parse_date(page["published_at"]),
            source_updated_at=None))
        for identity, payload in payloads:
            provenance[(index, identity)] = payload

    for row in pkg["pages"]:
        pair = (row["cancer_id"], row["canonical_url"])
        if pair in facts_by_pair or row["relevance_class"] == "not_relevant":
            continue
        sheet = decisions.get(row["canonical_url"], {})
        if (sheet.get("decision") or "").strip() == REJECT:
            skipped.append((pair[0], pair[1], "rejected by approver"))
        else:
            metadata_pairs.append(pair)
    return documents, provenance, metadata_pairs, skipped, warnings
# --- part 2: load execution with rights enforcement ---
def _stamp_rights(doc, sheet, approved, third_party):
    """Apply decision sheet rights onto a document. Never sets ELIGIBLE."""
    reviewer = (sheet.get("reviewer") or "").strip() or None
    reviewed = _parse_date(sheet.get("reviewed_at"))
    doc.publication_status = PublicationStatus.REVIEW_REQUIRED.value
    doc.permissible_use = (sheet.get("permissible_use") or "").strip() or None
    doc.rights_evidence_url = (sheet.get("rights_evidence_url") or "").strip() or None
    doc.rights_reviewer = reviewer
    doc.rights_reviewed_at = reviewed
    doc.redistribution_allowed = False
    doc.commercial_redistribution_allowed = False
    doc.full_text_storage_allowed = False
    doc.derived_summary_allowed = True
    doc.attribution_required = True
    if not doc.attribution_text:
        doc.attribution_text = ("Source: World Health Organization (WHO). "
                                "Licensed under CC BY-NC-SA 3.0 IGO.")
    if third_party:
        doc.third_party_permission_status = (
            ThirdPartyPermissionStatus.REQUIRED_NOT_SUBMITTED.value)
        doc.third_party_permission_notes = (
            "Third party components excluded; summaries only pending "
            "separate treatment.")
    else:
        doc.third_party_permission_status = (
            ThirdPartyPermissionStatus.NOT_APPLICABLE.value)
        doc.third_party_permission_notes = None
    if approved:
        doc.quarantine_reason = None
    else:
        note = (sheet.get("notes") or "").strip()
        doc.quarantine_reason = note or "No recorded approval for content."


def _withdraw_document(db, doc, reason):
    """Retire linked evidence without deleting citations or immutable history.

    A shared record or consensus fact cannot safely separate withdrawn source
    text from other contributors, so the whole affected item is withheld.
    Other records from those contributors remain untouched. Caller commits.
    """
    retired = 0
    db.flush()
    records = db.query(ContentRecord).filter(ContentRecord.sources.any(
        ContentSource.source_document_id == doc.id
    )).order_by(ContentRecord.id).populate_existing().with_for_update(key_share=True).all()
    for record in records:
        if not record.active:
            continue
        record.active = False
        record.version_number = next_version_number(db, record)
        db.add(ContentVersion(
            content_record_id=record.id, version_number=record.version_number,
            content=record.content, content_hash=compute_content_hash(record.content),
            change_type="RIGHTS_WITHDRAWN",
            change_reason=json.dumps({"document_id": doc.id, "reason": reason}),
        ))
        retired += 1
    invalidate_consensus(db, doc.id)
    return retired


def _reconciled_markers(db, source, incoming_urls):
    """Independent signs that WHO rows were reconciled after a raw import.

    A raw import only writes the package provenance values and never sets
    ELIGIBLE, so an exact approval, a withheld_* decision, a structured-fact
    receipt, or a restored incoming document proves later human decisions
    that a stale replay would overwrite. No single receipt is the only
    signal, and no database ID or file position is consulted.
    """
    markers = []
    statuses = {
        row[0] for row in db.query(WhoFactProvenance.rights_review_status)
        .join(ContentSource,
              ContentSource.content_record_id == WhoFactProvenance.content_record_id)
        .filter(ContentSource.source_id == SOURCE_ID,
                WhoFactProvenance.rights_review_status.isnot(None))
        .distinct()
    }
    reconciled = sorted(s for s in statuses
                          if s == WHO_APPROVED or s == "replaced_inactive"
                          or s.startswith("withheld_"))
    if reconciled:
        markers.append("reconciled provenance statuses (%s)"
                       % ", ".join(reconciled))
    receipt_docs = 0
    for doc in db.query(SourceDocument).filter(
            SourceDocument.source_id == source.id,
            SourceDocument.publication_record_reviews.isnot(None)):
        reviews = doc.publication_record_reviews
        if isinstance(reviews, dict) and any(
                isinstance(review, dict)
                and review.get("mode") == WHO_REVIEW_MODE
                for review in reviews.values()):
            receipt_docs += 1
    if receipt_docs:
        markers.append("%d document(s) carrying %s receipts"
                       % (receipt_docs, WHO_REVIEW_MODE))
    if incoming_urls:
        eligible = db.query(SourceDocument).filter(
            SourceDocument.source_id == source.id,
            SourceDocument.original_url.in_(incoming_urls),
            SourceDocument.publication_status == PublicationStatus.ELIGIBLE.value,
        ).count()
        if eligible:
            markers.append("%d incoming document(s) already ELIGIBLE" % eligible)
    return markers


def _assert_replay_safe(db, source, incoming_urls):
    markers = _reconciled_markers(db, source, incoming_urls)
    if not markers:
        return
    raise ValueError(
        "Refusing WHO reimport: this dataset already carries %s. A raw "
        "package replay would resurrect deleted records, reactivate "
        "inactive records and reset approvals, withheld decisions and "
        "document status without an error. No changes were made. Import "
        "into an empty store instead. For an explicit rejection, use "
        "the scoped withdrawal operation (run_who_withdrawal, CLI: "
        "--withdraw-only), which retires only the rejected documents "
        "without replaying the package."
        % "; ".join(markers))


def run_who_withdrawal(db, decisions, reason="Explicitly rejected by approver"):
    """Retire only explicitly rejected WHO documents, under the source lock.

    Every supplied entry must be an explicit REJECT; approvals, metadata
    decisions and missing decisions are ambiguous here and refuse the
    whole request before any mutation. Omitted URLs are never treated
    as withdrawals. The caller owns the transaction: commit to apply,
    roll back for a dry run. Returns withdrawn/skipped work accurately.
    """
    source = lock_source(db, SOURCE_ID)
    targets, ambiguous = [], []
    for url in sorted(decisions, key=str):
        sheet = decisions[url]
        # Keys must be exact: padded keys are refused, never normalised
        # into a different lookup.
        if not isinstance(url, str) or not url.strip() or url != url.strip():
            ambiguous.append("<blank or padded target>")
            continue
        # A present canonical_url must be a nonblank string naming this
        # key; null, blank, whitespace and non-string values refuse.
        # Only a genuinely absent field falls back to the key alone.
        if isinstance(sheet, dict) and "canonical_url" in sheet:
            supplied = sheet["canonical_url"]
            if not isinstance(supplied, str) or not supplied.strip() \
                    or supplied.strip() != url:
                ambiguous.append("%s (invalid row URL)" % url)
                continue
        try:
            decision = normalize_decision(
                sheet.get("decision") if isinstance(sheet, dict) else None)
        except ValueError:
            decision = ""
        if decision == REJECT:
            targets.append(url)
        else:
            ambiguous.append(url)
    if ambiguous:
        raise ValueError(
            "Refusing WHO withdrawal: %s are not unambiguous explicit "
            "REJECT decisions. Supply only documents to withdraw, keyed "
            "by the URL their row names; no changes were made."
            % ", ".join(ambiguous))
    if not targets:
        raise ValueError(
            "Refusing WHO withdrawal: no explicit REJECT targets were "
            "supplied. No changes were made.")
    manifest = {"withdrawn": [], "documents": 0, "retired": 0, "skipped": []}
    for url in targets:
        docs = db.query(SourceDocument).filter_by(
            source_id=source.id, original_url=url,
        ).order_by(SourceDocument.id).all()
        if not docs:
            manifest["skipped"].append("%s (no document)" % url)
            continue
        manifest["withdrawn"].append(url)
        for doc in docs:
            doc.publication_status = PublicationStatus.QUARANTINED.value
            doc.processing_status = "REJECTED"
            doc.derived_summary_allowed = False
            doc.quarantine_reason = reason
            manifest["documents"] += 1
            manifest["retired"] += _withdraw_document(db, doc, reason)
    db.flush()
    return manifest


def run_import(db, pkg, decisions, parser_version="who-handoff-v1",
               exclusions=None):
    """Execute the load inside the caller transaction. Returns a manifest."""
    from app.ingestion.who_exclusions import find_excluded_facts, subject_errors
    inconsistent = subject_errors(pkg)
    if inconsistent:
        raise ValueError(
            "Refusing WHO import: %s No changes were made."
            % " ".join(inconsistent))
    excluded = find_excluded_facts(pkg, exclusions)
    if excluded:
        # Refuse before any mutation: filtering would renumber sibling
        # identities or retire good records sharing the document.
        raise ValueError(
            "Refusing WHO import: package contains %d excluded deleted "
            "fact(s) (%s). Remove them from the package; deletions are "
            "permanent and no changes were made."
            % (len(excluded), ", ".join(
                "audit %s %s" % (entry.get("audit", "?"),
                                 entry["fingerprint"][:12])
                for entry in excluded)))
    documents, provenance, metadata_pairs, skipped, warnings = \
        build_documents(pkg, decisions)
    cancers = {}
    for row in pkg["pages"]:
        cancers[row["cancer_id"]] = (row["cancer_slug"], row["cancer_name"])
    page_by_pair = {(r["cancer_id"], r["canonical_url"]): r
                    for r in pkg["pages"]}
    source = lock_source(db, SOURCE_ID)
    incoming_urls = ({doc.original_url for doc in documents}
                     | {url for _cid, url in metadata_pairs}
                     | {url for _cid, url, _reason in skipped})
    _assert_replay_safe(db, source, incoming_urls)

    manifest = {"documents": 0, "created": 0, "updated": 0, "retired": 0,
                "provenance_rows": 0, "metadata_docs": 0,
                "skipped": ["%s %s (%s)" % item for item in skipped],
                "warnings": list(warnings)}
    for index, document in enumerate(documents):
        cancer = db.query(Cancer).filter(
            Cancer.slug == document.cancer_slug).one()
        result = refresh_document(db, document, parser_version=parser_version)
        manifest["documents"] += 1
        manifest["created"] += result["created"]
        manifest["updated"] += result["updated"]
        manifest["retired"] += result["retired"]
        doc = db.query(SourceDocument).filter_by(
            source_id=source.id, original_url=document.original_url,
            canonical_cancer_id=cancer.id).one()
        pair = next(cid for cid in cancers
                    if cancers[cid][0] == document.cancer_slug)
        page = page_by_pair[(pair, document.canonical_url)]
        sheet = decisions.get(document.canonical_url, {})
        _stamp_rights(doc, sheet, True,
                      page["third_party_content_flag"] == "TRUE")
        links = db.query(ContentSource).filter_by(
            source_id=source.id, source_document_id=doc.id).all()
        for link in links:
            record = db.get(ContentRecord, link.content_record_id)
            key = (record.category, record.subcategory or record.category,
                   record.audience)
            payload = provenance.get((index, key))
            if payload is None:
                continue
            existing = db.query(WhoFactProvenance).filter_by(
                content_record_id=record.id).one_or_none()
            if existing is None:
                db.add(WhoFactProvenance(content_record_id=record.id,
                                         **payload))
                manifest["provenance_rows"] += 1
            else:
                for field, value in payload.items():
                    setattr(existing, field, value)

    # Explicit rejection (including loss of qualifying relevance) also revokes
    # previously loaded content. A skipped new URL creates no document.
    for cid, url, reason in skipped:
        cancer = db.query(Cancer).filter(Cancer.slug == cancers[cid][0]).one()
        doc = db.query(SourceDocument).filter_by(
            source_id=source.id, original_url=url, canonical_cancer_id=cancer.id,
        ).one_or_none()
        if doc is not None:
            _stamp_rights(doc, decisions.get(url, {}), False,
                          page_by_pair[(cid, url)]["third_party_content_flag"] == "TRUE")
            doc.publication_status = PublicationStatus.QUARANTINED.value
            doc.processing_status = "REJECTED"
            doc.derived_summary_allowed = False
            doc.quarantine_reason = reason
            manifest["retired"] += _withdraw_document(db, doc, reason)

    seen_meta = set()
    for cid, url in metadata_pairs:
        if (cid, url) in seen_meta:
            continue
        seen_meta.add((cid, url))
        slug, name = cancers[cid]
        cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
        page = page_by_pair[(cid, url)]
        doc = db.query(SourceDocument).filter_by(
            source_id=source.id, original_url=url,
            canonical_cancer_id=cancer.id).one_or_none()
        if doc is None:
            doc = SourceDocument(
                source_id=source.id, original_url=url, canonical_url=url,
                title=page["page_title"] or url,
                canonical_cancer_id=cancer.id, source_cancer_name=name,
                language="en", country_code="GLOBAL",
                jurisdiction_scope="GLOBAL",
                content_hash=hashlib.sha256(
                    ("metadata-only|%s|%s" % (url, cid)).encode("utf-8")
                ).hexdigest(),
                license_status=source.license_status,
                processing_status="METADATA_ONLY")
            db.add(doc)
            db.flush()
            manifest["metadata_docs"] += 1
        doc.processing_status = "METADATA_ONLY"
        sheet = decisions.get(url, {})
        _stamp_rights(doc, sheet, False,
                      page["third_party_content_flag"] == "TRUE")
        if doc.publication_status == PublicationStatus.REVIEW_REQUIRED.value:
            doc.publication_status = PublicationStatus.QUARANTINED.value
        manifest["retired"] += _withdraw_document(db, doc, doc.quarantine_reason)
    db.flush()
    return manifest

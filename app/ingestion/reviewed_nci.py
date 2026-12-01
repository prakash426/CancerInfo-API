"""Append the four exact L012 approvals without granting publisher-wide rights."""
from datetime import datetime
from hashlib import sha256
import json
from pathlib import Path

from app.core.reviewed_nci import NCI_EXCERPT_MODE
from app.models import Cancer, ContentRecord, ContentSource, ContentVersion, Source, SourceDocument
from app.repositories.publication import PublicEvidence
from app.core.publication_access import publication_use


EXPECTED = {
    "RET-003-C01": ("brain-cns-cancer", "diagnosis", "https://www.cancer.gov/types/brain/patient/adult-brain-treatment-pdq"),
    "RET-004-C01": ("brain-cns-cancer", "treatment", "https://www.cancer.gov/types/brain/patient/adult-brain-treatment-pdq"),
    "RET-031-C01": ("penile-cancer", "diagnosis", "https://www.cancer.gov/types/penile/diagnosis-prognosis"),
    "RET-032-C01": ("penile-cancer", "treatment", "https://www.cancer.gov/types/penile/treatment"),
}


def identifier(kind, identity):
    return "l012-" + kind + "-" + sha256(identity.encode()).hexdigest()[:24]


def checked_text(root, filename, digest):
    path = (Path(root) / filename).resolve()
    if not path.is_relative_to(Path(root).resolve()):
        raise ValueError("Evidence path outside the review root")
    data = path.read_bytes()
    if sha256(data).hexdigest() != digest:
        raise ValueError("Evidence hash differs from owner approval")
    return data.decode("utf-8")


def _ensure(db, model, identity, fields):
    existing = db.get(model, identity)
    if existing is not None:
        if any(getattr(existing, field) != value for field, value in fields.items()):
            raise ValueError("Existing reviewed object differs; no overwrite allowed")
        return existing, False
    obj = model(id=identity, **fields)
    db.add(obj)
    db.flush()
    return obj, True


def import_candidates(db, manifest, root):
    """Atomic even when a caller catches an error and commits its outer session."""
    connection = db.connection()
    if connection.dialect.name == "sqlite" and not connection.connection.driver_connection.in_transaction:
        connection.exec_driver_sql("BEGIN")
    with db.begin_nested():
        return _import_candidates(db, manifest, root)


def _import_candidates(db, manifest, root):
    candidates = manifest["candidates"]
    if (len(candidates) != 4 or {c["candidate_id"] for c in candidates} != set(EXPECTED)
            or manifest.get("approval_status") != "OWNER_APPROVED"
            or not manifest.get("owner") or not manifest.get("approval_statement")):
        raise ValueError("Only the four exact owner-approved NCI candidates are supported")
    source = db.get(Source, "nci-us")
    if source is None or not source.active:
        raise ValueError("Existing active NCI registry entry required")
    texts = {}
    for candidate in candidates:
        cid = candidate["candidate_id"]
        slug, category, url = EXPECTED[cid]
        if (candidate["cancer_slug"], candidate["category"], candidate["source_url"]) != (slug, category, url):
            raise ValueError("Reviewed cancer, category or exact source URL changed")
        checked_text(root, candidate["original_file"], candidate["original_sha256"])
        texts[cid] = checked_text(root, candidate["eligible_file"], candidate["eligible_sha256"])
    baseline = {}
    for use in ("COMMERCIAL", "NONCOMMERCIAL"):
        token = publication_use.set(use)
        try:
            baseline[use] = {r.id for r in db.query(ContentRecord).filter(PublicEvidence(db).records())}
        finally:
            publication_use.reset(token)
    record_ids = set()
    created = 0
    for url in sorted({c["source_url"] for c in candidates}):
        group = [c for c in candidates if c["source_url"] == url]
        doc_id = identifier("doc", url)
        reviews = {}
        for c in group:
            cancer = db.query(Cancer).filter_by(slug=c["cancer_slug"]).one()
            rid = identifier("rec", c["candidate_id"])
            record_ids.add(rid)
            reviews[rid] = dict(
                mode=NCI_EXCERPT_MODE, sha256=c["eligible_sha256"],
                quote_sha256=sha256(b"").hexdigest(), source_url=url,
                copied_at=c["retrieved_at"], approval_status="OWNER_APPROVED",
                owner=manifest["owner"], approved_at=manifest["approved_at"],
                cancer_id=cancer.id, category=c["category"], audience="patient", country_code="US",
                scope_labels=c["scope_labels"], exact_limits=c["exact_limits"],
                presentation=c["presentation"], attribution_text=c["attribution_text"],
                source_title=c["source_title"], source_verified_at=c["source_verified_at"],
                review_due_at=c["review_due_at"], update_policy="WITHHOLD_AT_REVIEW_DEADLINE",
                original_sha256=c["original_sha256"], approval_reference=manifest["approval_reference"],
            )
        original_set = {c["candidate_id"]: c["original_sha256"] for c in group}
        doc_fields = dict(
            source_id="nci-us", original_url=url, canonical_url=url, title=group[0]["source_title"],
            source_document_type="REVIEWED_EXCERPT_SET", country_code="US", jurisdiction_scope="COUNTRY",
            language="en", content_hash=sha256(json.dumps(original_set, sort_keys=True).encode()).hexdigest(),
            source_updated_at=datetime.fromisoformat(group[0]["publisher_updated_at"]),
            retrieved_at=datetime.fromisoformat(group[0]["retrieved_at"]),
            last_verified_at=datetime.fromisoformat(group[0]["source_verified_at"]),
            publication_status="ELIGIBLE", license_status="PUBLIC_DOMAIN",
            rights_evidence_url="https://www.cancer.gov/policies/copyright-reuse",
            rights_reviewed_at=datetime.fromisoformat(manifest["approved_at"]), rights_reviewer=manifest["owner"],
            permissible_use="Only the four exact L012 eligible excerpts: SOURCE_CONTENT, eligible-text storage, anonymous/commercial/noncommercial API redistribution with credit, links and scope limits.",
            redistribution_allowed=True, commercial_redistribution_allowed=True,
            noncommercial_redistribution_allowed=True, approved_publication_content_types=["SOURCE_CONTENT"],
            full_text_storage_allowed=True, derived_summary_allowed=False, attribution_required=True,
            attribution_text=f"{group[0]['source_title']} was originally published by the National Cancer Institute. {url}",
            reuse_restrictions="NCI text excerpts only, not complete PDQ summaries. No logos, graphics, captions or video. Preserve exact limits and source links. Review deadlines withhold stale excerpts; no automatic text replacement. Exact excerpt hashes only; whole-page reuse not approved.",
            third_party_permission_status="NOT_APPLICABLE", third_party_permission_notes=manifest["third_party_decision"],
            quarantine_reason=None, publication_record_reviews=reviews,
        )
        _, added = _ensure(db, SourceDocument, doc_id, doc_fields)
        created += added
        for c in group:
            cancer = db.query(Cancer).filter_by(slug=c["cancer_slug"]).one()
            rid = identifier("rec", c["candidate_id"])
            content = texts[c["candidate_id"]]
            _, added = _ensure(db, ContentRecord, rid, dict(
                canonical_cancer_id=cancer.id, category=c["category"], subcategory="reviewed_nci_excerpt",
                content=content, content_type="SOURCE_CONTENT", country_code="US", region_code=None,
                jurisdiction_scope="COUNTRY", language="en", audience="patient", active=True, version_number=1))
            created += added
            _, added = _ensure(db, ContentSource, identifier("cite", c["candidate_id"]), dict(
                content_record_id=rid, source_id="nci-us", source_document_id=doc_id, source_url=url,
                source_updated_at=datetime.fromisoformat(c["publisher_updated_at"]),
                retrieved_at=datetime.fromisoformat(c["retrieved_at"]), last_verified_at=datetime.fromisoformat(c["source_verified_at"]),
                quote_snippet=None, attribution_text=c["attribution_text"]))
            created += added
            _, added = _ensure(db, ContentVersion, identifier("ver", c["candidate_id"]), dict(
                content_record_id=rid, version_number=1, content=content, content_hash=c["eligible_sha256"], change_type="NEW",
                change_reason=json.dumps(dict(document_id=doc_id, source_id="nci-us", url=url,
                    content_type="SOURCE_CONTENT", candidate_id=c["candidate_id"],
                    original_sha256=c["original_sha256"], approval_reference=manifest["approval_reference"]), sort_keys=True)))
            created += added
    for use in baseline:
        token = publication_use.set(use)
        try:
            actual = {r.id for r in db.query(ContentRecord).filter(PublicEvidence(db).records())}
        finally:
            publication_use.reset(token)
        if actual != baseline[use] | record_ids:
            raise ValueError("Publication manifest differs: unrelated visibility changed or reviewed excerpts withheld")
    return {"created_objects": created, "record_ids": sorted(record_ids), "document_count": 3,
            "record_count": 4, "commercial_and_noncommercial_manifests": "PASS"}

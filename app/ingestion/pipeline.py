"""
Ingestion Pipeline (Sections 31-35)

Source/document/section identity handling (CIAPI-L005/L007/L009):

- Records are resolved by full source/document/section identity (source,
  document, cancer, category, subcategory, audience), never by bare
  cancer/category/country. One source can no longer overwrite another
  source's content or inherit its citations, and two legitimate
  same-category sections resolve to independent records. Legacy NULL
  subcategory/audience values match only default identities; ambiguous
  legacy matches are refused.
- Content and provenance links change atomically per document inside one
  database transaction: a failing document rolls back without retiring or
  altering valid content from any source. Records with shared provenance
  require review before an adapter can update them.
- The unchanged-document shortcut is source-scoped, and documents carrying
  an ELIGIBLE publication decision are never silently replaced: upstream
  changes to approved documents fail closed for controlled review. Duplicate
  document identities and conflicting cancer assignments also require review.
- Job classification is honest: retrieval alone is never success,
  PARTIAL_SUCCESS requires applied work plus failures, zero-discovery
  succeeds with zero counts, and FAILED runs preserve the previous
  successful-crawl timestamp. Catastrophic failures roll back before the
  FAILED status is persisted.
- Version rows carry JSON provenance snapshots (shared with the controlled
  refresh path) instead of free-text reasons, so historical citations stay
  traceable. Snapshots without verifiable provenance stay internal.
- Unknown publisher dates remain null; retrieval time is never presented
  as a publisher date.
- Newly discovered documents stay fail-closed (REVIEW_REQUIRED) until a
  separate, deliberate rights review clears them for publication.

This pipeline never retires records: adapter output cannot prove a section
was removed rather than misparsed. Removals require the controlled
refresh path with full-extraction proof.
"""
import json
from datetime import datetime
from typing import Any, Dict, List, Optional
from sqlalchemy.exc import MultipleResultsFound
from sqlalchemy.orm import Session
from app.core.constants import (
    CANONICAL_CATEGORIES,
    ChangeType,
    IngestionStatus,
    LicenseStatus,
    PublicationStatus,
)
from app.models import (
    Cancer,
    ContentRecord,
    ContentSource,
    ContentVersion,
    IngestionJob,
    Source,
    SourceDocument,
    SourceHealth,
)
from app.normalization.hash import compute_content_hash
from app.normalization.taxonomy import normalize_category
from app.sources.registry import get_adapter

PIPELINE_PARSER_VERSION = "adapter-ingestion-v1"


class DocumentIngestionError(ValueError):
    """A single document failed identity or content validation."""


def build_ingestion_snapshot(
    *,
    record,
    link,
    source_id: str,
    document_id: str,
    source_locator=None,
    previous_provenance=None,
) -> str:
    """JSON provenance snapshot shared with the controlled refresh path."""
    snapshot = {
        "content_type": record.content_type,
        "parser_version": PIPELINE_PARSER_VERSION,
        "url": link.source_url,
        "source_id": source_id,
        "document_id": document_id,
        "source_locator": source_locator,
        "source_updated_at": (
            link.source_updated_at.isoformat() if link.source_updated_at else None
        ),
        "quote": link.quote_snippet,
        "attribution": link.attribution_text,
        "previous_provenance": previous_provenance,
    }
    return json.dumps(snapshot)


def _section_identity(section, category: str):
    return (category, section.subcategory or category, section.audience or "patient")


def _record_identity(record) -> tuple:
    """Normalized stored identity; NULLs collapse only to model defaults.

    A legacy row with NULL subcategory/audience can therefore match only a
    default-identity section, never a specialized one. Two such legacy rows
    normalize identically and are refused as ambiguous.
    """
    return (
        record.category,
        record.subcategory or record.category,
        record.audience or "patient",
    )


def _find_source_document(
    db: Session, source_id: str, original_url: str, cancer_slug: str
) -> Optional[SourceDocument]:
    try:
        doc = db.query(SourceDocument).filter_by(
            source_id=source_id, original_url=original_url
        ).one_or_none()
    except MultipleResultsFound as exc:
        raise DocumentIngestionError("Duplicate source-document identity requires review") from exc

    if doc is not None and doc.canonical_cancer_id is not None:
        cancer = db.get(Cancer, doc.canonical_cancer_id)
        if cancer is None or cancer.slug != cancer_slug:
            raise DocumentIngestionError("Conflicting source-document cancer identity requires review")
    return doc


def _ingest_document(
    db: Session, source: Source, norm_doc, counts: Dict[str, int]
) -> None:
    """Ingest one parsed document atomically; raises DocumentIngestionError."""
    if not norm_doc.sections:
        raise DocumentIngestionError("Empty extraction cannot replace accepted content")

    categories: List[str] = []
    for sec in norm_doc.sections:
        cat = normalize_category(sec.category)
        if cat not in CANONICAL_CATEGORIES or not (sec.content or "").strip():
            raise DocumentIngestionError("Unknown category or empty content")
        categories.append(cat)

    identities = [
        _section_identity(sec, cat)
        for sec, cat in zip(norm_doc.sections, categories)
    ]
    if len(identities) != len(set(identities)):
        raise DocumentIngestionError("Ambiguous duplicate section identity")

    doc = _find_source_document(db, source.id, norm_doc.original_url, norm_doc.cancer_slug)

    # One document, one database transaction: the caller commits on success
    # and rolls back on any failure. No savepoint is used: a released
    # savepoint must never be relied on to discard work on rollback.
    cancer = db.query(Cancer).filter(Cancer.slug == norm_doc.cancer_slug).first()
    if not cancer:
        cancer = Cancer(
            slug=norm_doc.cancer_slug,
            canonical_name=norm_doc.source_cancer_name,
            anatomical_site=norm_doc.source_cancer_name,
        )
        db.add(cancer)
        db.flush()

    if doc is None:
        doc = SourceDocument(
            source_id=source.id,
            original_url=norm_doc.original_url,
            canonical_url=norm_doc.canonical_url,
            title=norm_doc.title,
            canonical_cancer_id=cancer.id,
            source_cancer_name=norm_doc.source_cancer_name,
            language=norm_doc.language,
            country_code=norm_doc.country_code,
            jurisdiction_scope=norm_doc.jurisdiction_scope,
            source_updated_at=norm_doc.source_updated_at,
            content_hash=norm_doc.content_hash,
            processing_status="PROCESSED",
            publication_status=PublicationStatus.REVIEW_REQUIRED.value,
            license_status=LicenseStatus.REVIEW_REQUIRED.value,
            quarantine_reason="Newly discovered document pending rights review",
            third_party_permission_status="UNREVIEWED",
            redistribution_allowed=False,
            commercial_redistribution_allowed=False,
            retrieved_at=datetime.utcnow(),
            last_verified_at=datetime.utcnow(),
        )
        db.add(doc)
        db.flush()
    else:
        doc.content_hash = norm_doc.content_hash
        doc.canonical_url = norm_doc.canonical_url
        doc.title = norm_doc.title
        doc.source_updated_at = norm_doc.source_updated_at
        doc.last_verified_at = datetime.utcnow()

    section_url = norm_doc.canonical_url
    for sec, cat in zip(norm_doc.sections, categories):
        # Resolve by full source/document/section identity so two
        # legitimate same-category sections never overwrite each other,
        # and records provenanced to another source are never adopted.
        wanted = _section_identity(sec, cat)
        candidates = (
            db.query(ContentRecord)
            .join(
                ContentSource,
                ContentSource.content_record_id == ContentRecord.id,
            )
            .filter(
                ContentRecord.canonical_cancer_id == cancer.id,
                ContentRecord.category == cat,
                ContentRecord.country_code == norm_doc.country_code,
                ContentSource.source_id == source.id,
                ContentSource.source_document_id == doc.id,
            )
            .all()
        )
        matches = [rec for rec in candidates if _record_identity(rec) == wanted]
        if len(matches) > 1:
            raise DocumentIngestionError(
                "Legacy duplicate identity requires review"
            )
        existing_rec = matches[0] if matches else None
        link = None
        if existing_rec is not None:
            links = db.query(ContentSource).filter_by(content_record_id=existing_rec.id).limit(2).all()
            if len(links) > 1:
                raise DocumentIngestionError(
                    "Shared record provenance requires review"
                )
            if not links or (links[0].source_id, links[0].source_document_id) != (source.id, doc.id):
                raise DocumentIngestionError("Record provenance changed during ingestion")
            link = links[0]

        target_url = sec.source_url or section_url
        if existing_rec is None:
            new_rec = ContentRecord(
                canonical_cancer_id=cancer.id,
                category=cat,
                subcategory=sec.subcategory or cat,
                content=sec.content,
                content_type=sec.content_type,
                country_code=norm_doc.country_code,
                jurisdiction_scope=norm_doc.jurisdiction_scope,
                language=norm_doc.language,
                audience=sec.audience or "patient",
                disagreement_status=sec.disagreement_status,
                version_number=1,
                active=True,
            )
            db.add(new_rec)
            db.flush()

            new_link = ContentSource(
                content_record_id=new_rec.id,
                source_id=source.id,
                source_document_id=doc.id,
                source_url=target_url,
                source_updated_at=norm_doc.source_updated_at,
                retrieved_at=datetime.utcnow(),
                last_verified_at=datetime.utcnow(),
                quote_snippet=sec.quote_snippet,
                attribution_text=source.attribution_text,
            )
            db.add(new_link)
            db.flush()

            db.add(
                ContentVersion(
                    content_record_id=new_rec.id,
                    version_number=1,
                    content=sec.content,
                    change_type=ChangeType.NEW.value,
                    change_reason=build_ingestion_snapshot(
                        record=new_rec,
                        link=new_link,
                        source_id=source.id,
                        document_id=doc.id,
                        source_locator=sec.source_locator,
                    ),
                    content_hash=compute_content_hash(sec.content),
                )
            )
            counts["records_created"] += 1
            continue

        previous = {
            "url": link.source_url,
            "source_updated_at": (
                link.source_updated_at.isoformat()
                if link.source_updated_at
                else None
            ),
            "quote": link.quote_snippet,
            "attribution": link.attribution_text,
        }
        changed = (
            existing_rec.content != sec.content
            or link.source_url != target_url
            or link.source_updated_at != norm_doc.source_updated_at
            or link.quote_snippet != sec.quote_snippet
            or link.attribution_text != source.attribution_text
            or not existing_rec.active
        )
        existing_rec.content = sec.content
        existing_rec.subcategory = sec.subcategory or cat
        if existing_rec.audience is None:
            existing_rec.audience = sec.audience or "patient"
        existing_rec.active = True
        existing_rec.disagreement_status = sec.disagreement_status
        existing_rec.updated_at = datetime.utcnow()
        link.source_url = target_url
        link.source_updated_at = norm_doc.source_updated_at
        link.quote_snippet = sec.quote_snippet
        link.attribution_text = source.attribution_text
        link.last_verified_at = datetime.utcnow()
        if changed:
            existing_rec.version_number += 1
            db.add(
                ContentVersion(
                    content_record_id=existing_rec.id,
                    version_number=existing_rec.version_number,
                    content=sec.content,
                    change_type=ChangeType.UPDATED.value,
                    change_reason=build_ingestion_snapshot(
                        record=existing_rec,
                        link=link,
                        source_id=source.id,
                        document_id=doc.id,
                        source_locator=sec.source_locator,
                        previous_provenance=previous,
                    ),
                    content_hash=compute_content_hash(sec.content),
                    created_at=datetime.utcnow(),
                )
            )
            counts["records_updated"] += 1


async def run_ingestion_for_source(
    source_id: str,
    db: Session,
    mock_payloads: Optional[Dict[str, str]] = None,
) -> Dict[str, Any]:
    """
    Executes an ingestion cycle for the given source_id.
    """
    source = db.query(Source).filter(Source.id == source_id).first()
    if not source:
        raise ValueError(f"Source '{source_id}' not found in registry.")

    adapter = get_adapter(source_id)
    if not adapter:
        raise ValueError(f"No registered adapter for source '{source_id}'.")

    job = IngestionJob(
        source_id=source.id,
        start_time=datetime.utcnow(),
        status=IngestionStatus.RUNNING.value,
    )
    db.add(job)
    db.commit()

    pages_discovered = 0
    pages_retrieved = 0
    pages_changed = 0
    records_created = 0
    records_updated = 0
    parser_failures = 0
    error_details = []

    try:
        targets = await adapter.discover_urls()
        pages_discovered = len(targets)
        job.pages_discovered = pages_discovered
        db.commit()

        for target in targets:
            url = target["url"]
            c_slug = target["cancer_slug"]
            c_name = target["source_cancer_name"]

            html = None

            # Check mock/fixture payload or fetch live
            if mock_payloads and url in mock_payloads:
                html = mock_payloads[url]
            else:
                html, _etag, _last_mod = await adapter.fetch_url(url)

            if not html:
                error_details.append({"url": url, "error": "fetch_failed_or_empty"})
                continue

            pages_retrieved += 1
            content_hash = compute_content_hash(html)

            # Source-scoped identity: identical URLs or hashes across
            # different sources never imply the same document.
            try:
                existing_doc = _find_source_document(db, source.id, url, c_slug)
            except DocumentIngestionError as exc:
                parser_failures += 1
                error_details.append({"url": url, "error": str(exc)})
                db.rollback()
                continue

            if existing_doc and existing_doc.content_hash == content_hash:
                # Unchanged
                existing_doc.last_verified_at = datetime.utcnow()
                db.commit()
                continue

            if (
                existing_doc is not None
                and existing_doc.content_hash != content_hash
                and existing_doc.publication_status == PublicationStatus.ELIGIBLE.value
            ):
                # Approved content changed upstream. Ordinary ingestion must
                # not silently replace it; route to controlled review with
                # every existing record, citation and version preserved.
                parser_failures += 1
                error_details.append({
                    "url": url,
                    "error": "approved_document_changed_upstream_review_required",
                })
                continue

            try:
                norm_doc = adapter.parse_document(
                    html_content=html,
                    url=url,
                    cancer_slug=c_slug,
                    source_cancer_name=c_name,
                )
            except Exception as pe:
                parser_failures += 1
                error_details.append({"url": url, "error": str(pe)})
                db.rollback()
                continue

            counts = {"records_created": 0, "records_updated": 0}
            try:
                _ingest_document(db, source, norm_doc, counts)
            except DocumentIngestionError as de:
                parser_failures += 1
                error_details.append({"url": url, "error": str(de)})
                db.rollback()
                continue
            except Exception as de:
                parser_failures += 1
                error_details.append({"url": url, "error": str(de)})
                db.rollback()
                continue

            records_created += counts["records_created"]
            records_updated += counts["records_updated"]
            pages_changed += 1
            db.commit()

        # Classification: retrieval alone is never success. PARTIAL_SUCCESS
        # requires applied work plus failures; anything failed with nothing
        # applied is FAILED. Zero-discovery and all-unchanged runs succeed
        # with zero counts.
        applied = (records_created + records_updated) > 0
        if error_details:
            job.status = (
                IngestionStatus.PARTIAL_SUCCESS.value
                if applied
                else IngestionStatus.FAILED.value
            )
        else:
            job.status = IngestionStatus.SUCCESS.value

        # Update source health. Zero discovery teaches nothing about
        # reachability, so it touches only last_check. A FAILED run never
        # moves the successful-crawl timestamp.
        health = db.query(SourceHealth).filter(SourceHealth.source_id == source.id).first()
        if not health:
            health = SourceHealth(source_id=source.id)
            db.add(health)
        health.last_check = datetime.utcnow()
        if pages_discovered > 0:
            health.is_reachable = pages_retrieved > 0
            if job.status == IngestionStatus.FAILED.value:
                health.consecutive_failures = (health.consecutive_failures or 0) + 1
                health.alert_status = "DEGRADED"
            else:
                health.last_successful_crawl = datetime.utcnow()
                health.consecutive_failures = 0
                health.alert_status = "HEALTHY"

        job.end_time = datetime.utcnow()
        job.pages_retrieved = pages_retrieved
        job.pages_changed = pages_changed
        job.records_created = records_created
        job.records_updated = records_updated
        job.parser_failures = parser_failures
        job.error_details = {"errors": error_details}
        db.commit()

    except Exception as e:
        # The session may hold a failed transaction: roll back before
        # persisting the FAILED status through a fresh read of the job row.
        db.rollback()
        try:
            fresh = db.get(IngestionJob, job.id) if job.id is not None else None
            if fresh is not None:
                fresh.status = IngestionStatus.FAILED.value
                fresh.end_time = datetime.utcnow()
                fresh.error_details = {"exception": str(e)}
                db.commit()
        except Exception:
            db.rollback()
        raise e
    finally:
        await adapter.close()

    return {
        "job_id": job.id,
        "status": job.status,
        "pages_discovered": pages_discovered,
        "pages_retrieved": pages_retrieved,
        "pages_changed": pages_changed,
        "records_created": records_created,
        "records_updated": records_updated,
        "parser_failures": parser_failures,
    }

"""Replace a reviewed extraction atomically inside the caller's transaction."""
from datetime import datetime

from sqlalchemy.orm import joinedload

from app.core.constants import CANONICAL_CATEGORIES, ChangeType
from app.ingestion.history import append_version, citation_snapshot, invalidate_consensus, lock_source
from app.models import Cancer, ContentRecord, ContentSource, SourceDocument


def refresh_document(db, document, *, parser_version="shared-readers-v1"):
    if not document.sections:
        raise ValueError("Empty extraction cannot replace accepted content")
    identities = [
        (section.category, section.subcategory or section.category, section.audience or "patient")
        for section in document.sections
    ]
    if len(identities) != len(set(identities)):
        raise ValueError("Ambiguous duplicate section identity")
    if any(section.category not in CANONICAL_CATEGORIES or not section.content.strip()
           for section in document.sections):
        raise ValueError("Unknown category or empty content")

    source = lock_source(db, document.source_id)
    if not source.active:
        raise ValueError("Inactive source")
    cancer = db.query(Cancer).filter_by(slug=document.cancer_slug).one()
    created = updated = retired = 0
    with db.begin_nested():
        doc = db.query(SourceDocument).filter_by(
            source_id=source.id, original_url=document.original_url, canonical_cancer_id=cancer.id,
        ).populate_existing().one_or_none()
        existing_document = doc is not None
        title_changed = existing_document and doc.title != document.title
        document_changed = existing_document and (
            title_changed or doc.canonical_url != document.canonical_url
            or doc.content_hash != document.content_hash
            or doc.source_updated_at != document.source_updated_at
        )
        if doc is None:
            doc = SourceDocument(
                source_id=source.id, original_url=document.original_url, title=document.title,
                content_hash=document.content_hash, canonical_cancer_id=cancer.id,
                source_cancer_name=document.source_cancer_name, language=document.language,
                country_code=document.country_code, jurisdiction_scope=document.jurisdiction_scope,
                license_status=source.license_status, processing_status="PROCESSED",
            )
            db.add(doc)
            db.flush()
        doc.canonical_url = document.canonical_url
        doc.title = document.title
        doc.content_hash = document.content_hash
        doc.source_updated_at = document.source_updated_at
        doc.last_verified_at = datetime.utcnow()

        old = {}
        links = db.query(ContentSource).filter_by(source_id=source.id, source_document_id=doc.id).options(
            joinedload(ContentSource.content_record).selectinload(ContentRecord.sources)
        ).populate_existing()
        for link in links:
            record = link.content_record
            key = (record.category, record.subcategory or record.category, record.audience or "patient")
            if key in old:
                raise ValueError("Legacy duplicate identity requires review")
            old[key] = (record, link)

        for section, key in zip(document.sections, identities):
            target_url = section.source_url or document.canonical_url
            pair = old.pop(key, None)
            previous = None
            if pair is None:
                record = ContentRecord(
                    canonical_cancer_id=cancer.id, category=key[0], subcategory=key[1],
                    audience=key[2], content=section.content, content_type=section.content_type,
                    country_code=document.country_code, jurisdiction_scope=document.jurisdiction_scope,
                    language=document.language, version_number=1, active=True,
                )
                db.add(record)
                db.flush()
                link = ContentSource(content_record_id=record.id, source_id=source.id,
                                     source_document_id=doc.id, source_url=target_url)
                db.add(link)
                change_type = ChangeType.NEW.value
                created += 1
            else:
                record, link = pair
                changed = (
                    title_changed or record.content != section.content
                    or record.content_type != section.content_type or not record.active
                    or link.source_url != target_url
                    or link.source_updated_at != document.source_updated_at
                    or link.quote_snippet != section.quote_snippet
                    or link.attribution_text != source.attribution_text
                )
                if not changed:
                    link.last_verified_at = datetime.utcnow()
                    continue
                if len(record.sources) != 1:
                    raise ValueError("Shared record provenance requires review")
                previous = citation_snapshot(link)
                change_type = ChangeType.UPDATED.value
                updated += 1

            record.content = section.content
            record.content_type = section.content_type
            record.active = True
            record.disagreement_status = section.disagreement_status
            link.source_url = target_url
            link.source_updated_at = document.source_updated_at
            link.quote_snippet = section.quote_snippet
            link.attribution_text = source.attribution_text
            link.last_verified_at = datetime.utcnow()
            append_version(db, record, link, doc, change_type=change_type, parser_version=parser_version,
                           source_locator=section.source_locator, previous_provenance=previous)

        for record, link in old.values():
            if record.active:
                if len(record.sources) != 1:
                    raise ValueError("Shared record provenance requires review")
                record.active = False
                append_version(db, record, link, doc, change_type=ChangeType.REMOVED_FROM_SOURCE.value,
                               parser_version=parser_version)
                retired += 1
        if existing_document and (document_changed or created or updated or retired):
            invalidate_consensus(db, doc.id)
        db.flush()
    return {"created": created, "updated": updated, "retired": retired}

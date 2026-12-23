"""Transaction guards and immutable evidence for ingestion and refresh."""
import json
from datetime import datetime

from sqlalchemy import func

from app.models import ConsensusFact, ConsensusFactSource, ContentVersion, Source
from app.normalization.hash import compute_content_hash


def lock_source(db, source_id):
    """Serialize writes even when the source document does not exist yet."""
    connection = db.connection()
    if connection.dialect.name == "sqlite":
        # Start the outer transaction before a refresh savepoint or any read of
        # mutable evidence. A released SQLite savepoint must not commit it.
        if not connection.connection.driver_connection.in_transaction:
            connection.exec_driver_sql("BEGIN IMMEDIATE")
    return db.query(Source).filter_by(id=source_id).populate_existing().with_for_update(
        key_share=True
    ).one()


def next_version_number(db, record):
    """Allocate after locking the writer; also respect existing lower counters."""
    stored_number = db.query(func.max(ContentVersion.version_number)).filter(
        ContentVersion.content_record_id == record.id
    ).scalar()
    return max(record.version_number or 0, stored_number or 0) + 1


def citation_snapshot(link):
    return {
        "url": link.source_url,
        "source_updated_at": link.source_updated_at.isoformat() if link.source_updated_at else None,
        "quote": link.quote_snippet,
        "attribution": link.attribution_text,
    }


def append_version(db, record, link, document, *, change_type, parser_version,
                   source_locator=None, previous_provenance=None):
    if change_type != "NEW":
        record.version_number = next_version_number(db, record)
    created_at = datetime.utcnow()
    copied_at = link.retrieved_at if change_type == "NEW" and link.retrieved_at else created_at
    snapshot = {
        **citation_snapshot(link),
        "content_type": record.content_type,
        "parser_version": parser_version,
        "source_id": link.source_id,
        "document_id": document.id,
        "document_title": document.title,
        "document_attribution": document.attribution_text,
        "copied_at": copied_at.isoformat(),
        "url_was_document_url": link.source_url in (document.original_url, document.canonical_url),
        "source_locator": source_locator,
        "previous_provenance": previous_provenance,
    }
    db.add(ContentVersion(
        content_record_id=record.id, version_number=record.version_number,
        content=record.content, content_hash=compute_content_hash(record.content),
        change_type=change_type, change_reason=json.dumps(snapshot), created_at=created_at,
    ))


def invalidate_consensus(db, document_id):
    """Withhold dependent facts while retaining their original evidence links."""
    for fact in db.query(ConsensusFact).filter(
        ConsensusFact.active.is_(True),
        ConsensusFact.corroborating_sources.any(ConsensusFactSource.source_document_id == document_id),
    ):
        fact.active = False

"""Rights decisions for disposable fixtures only, never a source clearance."""
from datetime import datetime

from app.models import SourceDocument
from app.models import WhoFactProvenance
from app.core.who_record_rights import WHO_APPROVED, review_snapshot


def approve_test_who_fact(db, doc, record, link):
    """Synthetic exact record approval; never use this helper on actual data."""
    provenance = WhoFactProvenance(
        content_record_id=record.id, rights_review_status=WHO_APPROVED,
        heading_path="Synthetic test heading", source_locator="Synthetic locator",
    )
    db.add(provenance)
    db.flush()
    receipt = review_snapshot(record, link, doc, provenance)
    receipt.update(
        reviewer="Synthetic test fixture",
        reviewed_at="2026-12-20T00:00:00+00:00",
        rights_evidence_url="https://example.invalid/test-only-rights",
        permission_reference="Synthetic testing only",
        decision_notes="Synthetic reviewed structured fact",
    )
    doc.publication_record_reviews = {record.id: receipt}
    db.flush()
    return provenance


def approve_test_document(doc):
    doc.publication_status = "ELIGIBLE"
    doc.rights_evidence_url = "https://example.invalid/test-only-rights"
    doc.rights_reviewed_at = datetime(2026, 11, 2)
    doc.rights_reviewer = "Synthetic test fixture"
    doc.permissible_use = "Synthetic regression testing only"
    doc.redistribution_allowed = True
    doc.commercial_redistribution_allowed = True
    doc.full_text_storage_allowed = True
    doc.derived_summary_allowed = True
    doc.attribution_required = True
    doc.attribution_text = "Synthetic document attribution"
    doc.third_party_permission_status = "NOT_APPLICABLE"
    doc.third_party_permission_notes = None
    doc.quarantine_reason = None
    return doc


def add_public_document(db, source_id, url, country="GLOBAL"):
    doc = approve_test_document(SourceDocument(
        source_id=source_id, original_url=url, canonical_url=url,
        title="Synthetic public evidence", country_code=country,
        content_hash="0" * 64,
    ))
    db.add(doc)
    db.flush()
    return doc

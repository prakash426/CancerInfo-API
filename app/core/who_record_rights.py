"""Explicit, version-bound clearance for WHO structured facts.

The document policy is necessary but not sufficient. Existing JSON record
reviews are reused; no schema or source-wide permission change is needed.
"""
from datetime import datetime
from hashlib import sha256
from urllib.parse import urlparse

WHO_SOURCE_ID = "who-global"
WHO_APPROVED = "approved_noncommercial"
WHO_REVIEW_MODE = "WHO_STRUCTURED_FACT"
PROVENANCE_FIELDS = (
    "heading_path", "source_locator", "match_locations", "geography",
    "population", "reference_period", "units", "denominator", "limitations",
    "retrieved_at_utc",
)
RECORD_FIELDS = (
    "canonical_cancer_id", "category", "subcategory", "content_type",
    "country_code", "region_code", "jurisdiction_scope", "language", "audience",
)


def review_snapshot(record, link, doc, provenance):
    """Bind the clearance to exactly the text, classification and evidence."""
    if link.retrieved_at is None or record.version_number is None:
        raise ValueError("Missing record version or citation retrieval timestamp")
    return {
        "mode": WHO_REVIEW_MODE,
        "sha256": sha256(record.content.encode("utf-8")).hexdigest(),
        "quote_sha256": sha256((link.quote_snippet or "").encode("utf-8")).hexdigest(),
        "source_url": link.source_url,
        "source_document_hash": doc.content_hash,
        "source_document_id": doc.id,
        "source_id": link.source_id,
        "copied_at": link.retrieved_at.isoformat(),
        "record_version": record.version_number,
        "record_context": {field: getattr(record, field) for field in RECORD_FIELDS},
        "provenance": {field: getattr(provenance, field) for field in PROVENANCE_FIELDS},
    }


def reviewed_who_fact(record, link, doc, provenance):
    """Unknown/missing/stale evidence never acts as an approval."""
    if (doc is None or provenance is None
            or provenance.content_record_id != record.id
            or provenance.rights_review_status != WHO_APPROVED
            or record.content_type != "STRUCTURED_EXTRACTION"
            or link.source_id != WHO_SOURCE_ID or doc.source_id != WHO_SOURCE_ID):
        return False
    reviews = doc.publication_record_reviews
    review = reviews.get(record.id) if isinstance(reviews, dict) else None
    if not isinstance(review, dict):
        return False
    for key in ("reviewer", "reviewed_at", "rights_evidence_url", "permission_reference", "decision_notes"):
        if not isinstance(review.get(key), str) or not review[key].strip():
            return False
    try:
        datetime.fromisoformat(review["reviewed_at"])
        evidence = urlparse(review["rights_evidence_url"])
        if evidence.scheme not in {"http", "https"} or not evidence.netloc:
            return False
        expected = review_snapshot(record, link, doc, provenance)
    except (ValueError, TypeError, AttributeError):
        return False
    return all(key in review and review[key] == value for key, value in expected.items())

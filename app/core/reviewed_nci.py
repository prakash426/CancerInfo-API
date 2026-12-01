"""Metadata and expiry rules for exact owner-reviewed NCI text excerpts."""
from datetime import datetime, timezone
from urllib.parse import urlsplit


NCI_EXCERPT_MODE = "NCI_REVIEWED_EXCERPT"


def record_review(record, link):
    document = getattr(link, "source_document", None)
    reviews = getattr(document, "publication_record_reviews", None)
    review = reviews.get(record.id) if isinstance(reviews, dict) else None
    return review if isinstance(review, dict) else {}


def utc_time(value):
    parsed = datetime.fromisoformat(value)
    return parsed.replace(tzinfo=timezone.utc) if parsed.tzinfo is None else parsed.astimezone(timezone.utc)


def valid_nci_review(review, record, link, now=None):
    """A stale or incomplete review withholds text, never refreshes it silently."""
    if review.get("mode") != NCI_EXCERPT_MODE or link.source_id != "nci-us":
        return False
    url = urlsplit(link.source_url or "")
    if url.scheme != "https" or url.hostname != "www.cancer.gov":
        return False
    for field in ("scope_labels", "exact_limits"):
        values = review.get(field)
        if not isinstance(values, list) or not values or any(
                not isinstance(value, str) or not value.strip() for value in values):
            return False
    if (review.get("approval_status") != "OWNER_APPROVED"
            or not isinstance(review.get("owner"), str) or not review["owner"].strip()
            or review.get("cancer_id") != record.canonical_cancer_id
            or review.get("category") != record.category
            or review.get("audience") != record.audience
            or review.get("country_code") != record.country_code
            or review.get("update_policy") != "WITHHOLD_AT_REVIEW_DEADLINE"
            or not isinstance(review.get("attribution_text"), str)
            or not review["attribution_text"].strip()
            or not isinstance(review.get("source_title"), str)
            or not review["source_title"].strip()
            or review.get("presentation") not in {"NCI_TEXT_EXCERPT", "NCI_PDQ_TEXT_EXCERPT"}):
        return False
    try:
        copied = utc_time(review["copied_at"])
        approved = utc_time(review["approved_at"])
        verified = utc_time(review["source_verified_at"])
        deadline = utc_time(review["review_due_at"])
    except (KeyError, ValueError, TypeError, OverflowError):
        return False
    current = now or datetime.now(timezone.utc)
    return copied <= verified <= approved <= current < deadline


def public_review_metadata(record, link):
    """Keep the same labels and per-excerpt credit on every delivery surface."""
    review = record_review(record, link)
    if review.get("mode") != NCI_EXCERPT_MODE:
        return {}
    return {key: review[key] for key in (
        "scope_labels", "exact_limits", "presentation", "attribution_text",
        "source_title", "source_verified_at", "review_due_at", "update_policy")}

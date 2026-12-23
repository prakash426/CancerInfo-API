"""Exact WHO fact permission tests on SQLite and migrated PostgreSQL."""
import copy
import json
from datetime import datetime

import pytest

from app.models import ContentRecord, ContentSource, ContentVersion
from app.normalization.hash import compute_content_hash
from publication_support import approve_test_who_fact
from test_content_use_eligibility import approved_headers, review  # noqa: F401
from test_public_contract import db_session  # noqa: F401
from test_publication_gates import gate_data, assert_withheld  # noqa: F401


@pytest.fixture
def who_fact(db_session, gate_data):
    doc, rec, _, link, citation, version = gate_data
    review(doc)
    doc.source_id = link.source_id = citation.source_id = "who-global"
    snapshot = json.loads(version.change_reason)
    snapshot.update(source_id="who-global", content_type="STRUCTURED_EXTRACTION")
    version.change_reason = json.dumps(snapshot)
    db_session.flush()
    return gate_data


def test_eligible_document_does_not_clear_unreviewed_fact(client, who_fact, approved_headers):
    assert_withheld(client)
    client.headers.update(approved_headers)
    assert_withheld(client)
    assert client.get("/v1/facts?ids=gate-record").json()["data"] == []
    metrics = client.get("/v1/sources/who-global").json()["data"]
    assert metrics["document_count"] == metrics["records_supported_count"] == 0


def test_only_exact_approved_fact_is_delivered_via_approved_access(
    client, db_session, who_fact, approved_headers
):
    doc, rec, _, link, _, version = who_fact
    approve_test_who_fact(db_session, doc, rec, link)
    other = ContentRecord(
        id="unreviewed-who-sibling", canonical_cancer_id=rec.canonical_cancer_id,
        category=rec.category, content="gatedneedle unreviewed sibling",
        content_type="STRUCTURED_EXTRACTION", active=True,
    )
    db_session.add(other)
    db_session.flush()
    db_session.add(ContentSource(
        content_record_id=other.id, source_id=doc.source_id,
        source_document_id=doc.id, source_url=doc.original_url,
    ))
    db_session.flush()
    # Anonymous, invalid and cross-subscriber requests must not see WHO.
    for headers in ({}, {**approved_headers, "X-API-Key": "invalid"},
                    {**approved_headers, "X-RapidAPI-User": "bob"}):
        assert client.get("/v1/facts?ids=gate-record", headers=headers).json()["data"] == []
    client.headers.update(approved_headers)
    category = client.get("/v1/cancers/gate-cancer/symptoms").json()
    assert len(category["data"]["records"]) == 1
    assert not category["data"]["items"]
    assert category["pagination"]["total_records"] == 1
    assert len(client.get("/v1/facts?ids=gate-record").json()["data"]) == 1
    assert client.get("/v1/facts?ids=unreviewed-who-sibling").json()["data"] == []
    search = client.get("/v1/search?q=gatedneedle&limit=1&source=who-global").json()
    assert search["pagination"]["total_records"] == 1
    assert len(search["data"]["results"]) == 1
    assert client.get("/v1/coverage?cancer=gate-cancer").json()["data"]["total_content_records"] == 1
    metrics = client.get("/v1/sources/who-global").json()["data"]
    assert metrics["document_count"] == metrics["records_supported_count"] == 1
    assert len(client.get("/v1/cancers/gate-cancer/sections").json()["data"]) == 1
    assert len(client.get("/v1/cancers/gate-cancer/versions").json()["data"]) == 1
    version.content = "Unreviewed earlier WHO text"
    version.content_hash = compute_content_hash(version.content)
    db_session.flush()
    assert client.get("/v1/cancers/gate-cancer/versions").json()["data"] == []
    # Even an accidental commercial document grant cannot release WHO.
    doc.commercial_redistribution_allowed = True
    db_session.flush()
    for name in approved_headers:
        client.headers.pop(name)
    assert_withheld(client)


@pytest.mark.parametrize("damage", [
    "pending", "third_party_review_required", "withheld_iarc", "unknown", "null",
    "missing_provenance", "missing_receipt", "malformed_receipt", "missing_reviewer",
    "wrong_mode", "text", "quote", "url", "retrieved", "document_hash", "version",
    "category", "population", "provenance_locator", "document_hold", "inactive",
])
def test_fact_clearance_revokes_on_any_unreviewed_change(
    client, db_session, who_fact, approved_headers, damage
):
    doc, rec, _, link, _, _ = who_fact
    provenance = approve_test_who_fact(db_session, doc, rec, link)
    client.headers.update(approved_headers)
    assert len(client.get("/v1/facts?ids=gate-record").json()["data"]) == 1
    if damage in ("pending", "third_party_review_required", "withheld_iarc", "unknown"):
        provenance.rights_review_status = damage
    elif damage == "null":
        provenance.rights_review_status = None
    elif damage == "missing_provenance":
        db_session.delete(provenance)
    elif damage == "missing_receipt":
        doc.publication_record_reviews = None
    elif damage == "malformed_receipt":
        doc.publication_record_reviews = ["not a receipt"]
    elif damage in ("missing_reviewer", "wrong_mode"):
        receipt = copy.deepcopy(doc.publication_record_reviews)
        if damage == "missing_reviewer":
            del receipt[rec.id]["reviewer"]
        else:
            receipt[rec.id]["mode"] = "UNCHANGED_EXCERPT"
        doc.publication_record_reviews = receipt
    elif damage == "text":
        rec.content += " altered"
    elif damage == "quote":
        link.quote_snippet = "altered"
    elif damage == "url":
        link.source_url += "/altered"
    elif damage == "retrieved":
        link.retrieved_at = datetime(2000, 1, 1)
    elif damage == "document_hash":
        doc.content_hash = "9" * 64
    elif damage == "version":
        rec.version_number += 1
    elif damage == "category":
        rec.category = "overview"
    elif damage == "population":
        provenance.population = "altered"
    elif damage == "provenance_locator":
        provenance.source_locator = "altered"
    elif damage == "document_hold":
        doc.publication_status = "REVIEW_REQUIRED"
    elif damage == "inactive":
        rec.active = False
    db_session.flush()
    assert client.get("/v1/facts?ids=gate-record").json()["data"] == []
    assert_withheld(client)

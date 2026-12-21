"""Use-specific approvals cannot be inferred from status or source identity."""
import asyncio
import hashlib
from types import SimpleNamespace

import httpx
import pytest
from pydantic import ValidationError
from starlette.datastructures import Headers

from publication_support import approve_test_document, approve_test_who_fact
from app.core.rights_validation import evaluate_publication_eligibility
from app.core.config import Settings, settings
from app.database.session import get_db
from app.main import app
from app.core.publication_access import approved_use, publication_use
from test_publication_gates import gate_data, assert_withheld
from test_public_contract import db_session  # noqa: F401

KEY = "synthetic-noncommercial-key-for-tests-only"


def review(doc):
    doc.commercial_redistribution_allowed = False
    doc.full_text_storage_allowed = False
    doc.noncommercial_redistribution_allowed = True
    doc.approved_publication_content_types = ["STRUCTURED_EXTRACTION", "DERIVED_SUMMARY"]
    return doc


def test_noncommercial_summary_does_not_need_full_text_storage():
    doc = review(approve_test_document(SimpleNamespace()))
    for kind in doc.approved_publication_content_types:
        assert evaluate_publication_eligibility(doc, content_type=kind, publication_use="NONCOMMERCIAL")[0]
    assert not evaluate_publication_eligibility(doc, content_type="SOURCE_CONTENT", publication_use="NONCOMMERCIAL")[0]
    assert not evaluate_publication_eligibility(doc, content_type="DERIVED_SUMMARY")[0]


@pytest.mark.parametrize("field,value", [
    ("redistribution_allowed", False), ("noncommercial_redistribution_allowed", None),
    ("noncommercial_redistribution_allowed", False), ("approved_publication_content_types", None),
    ("approved_publication_content_types", []), ("approved_publication_content_types", "DERIVED_SUMMARY"),
    ("approved_publication_content_types", ["DERIVED_SUMMARY", "UNKNOWN"]),
    ("derived_summary_allowed", False), ("third_party_permission_status", "REQUIRED_NOT_SUBMITTED"),
    ("rights_reviewer", None), ("publication_status", "REVIEW_REQUIRED"),
])
def test_noncommercial_approval_still_fails_closed(field, value):
    doc = review(approve_test_document(SimpleNamespace()))
    setattr(doc, field, value)
    assert not evaluate_publication_eligibility(doc, content_type="DERIVED_SUMMARY", publication_use="NONCOMMERCIAL")[0]


@pytest.mark.parametrize("kind", [None, "UNKNOWN", "TRANSLATION", "SOURCE_CONTENT", [], {}])
def test_output_must_match_exact_reviewed_type(kind):
    doc = review(approve_test_document(SimpleNamespace()))
    assert not evaluate_publication_eligibility(doc, content_type=kind, publication_use="NONCOMMERCIAL")[0]
    assert not evaluate_publication_eligibility(doc, content_type="DERIVED_SUMMARY", publication_use="UNKNOWN")[0]


@pytest.fixture
def approved_headers(monkeypatch):
    proxy_secret = "synthetic-gateway-secret"
    monkeypatch.setattr(settings, "RAPIDAPI_PROXY_SECRET_SHA256", hashlib.sha256(proxy_secret.encode()).hexdigest())
    monkeypatch.setattr(settings, "NONCOMMERCIAL_SUBSCRIBER_KEYS", {
        "alice": hashlib.sha256(KEY.encode()).hexdigest(),
        "bob": hashlib.sha256((KEY + "-bob").encode()).hexdigest(),
    })
    return {"X-RapidAPI-User": "alice", "X-API-Key": KEY, "X-RapidAPI-Proxy-Secret": proxy_secret}


def test_only_the_assigned_pair_through_the_gateway_is_approved(approved_headers, monkeypatch):
    assert approved_use(Headers(approved_headers)) == "NONCOMMERCIAL"
    assert approved_use(Headers({**approved_headers, "X-RapidAPI-User": "bob", "X-API-Key": KEY + "-bob"})) == "NONCOMMERCIAL"
    for name in approved_headers:
        missing = {k: v for k, v in approved_headers.items() if k != name}
        assert approved_use(Headers(missing)) == "COMMERCIAL"
        assert approved_use(Headers({**approved_headers, name: "unrecognized"})) == "COMMERCIAL"
        raw = Headers(approved_headers).raw + [(name.lower().encode(), b"other")]
        assert approved_use(Headers(raw=raw)) == "COMMERCIAL"
        assert approved_use(Headers({**approved_headers, name: approved_headers[name] + ",other"})) == "COMMERCIAL"
    assert approved_use(Headers({**approved_headers, "X-RapidAPI-User": "bob"})) == "COMMERCIAL"
    monkeypatch.setattr(settings, "RAPIDAPI_PROXY_SECRET_SHA256", "")
    assert approved_use(Headers(approved_headers)) == "COMMERCIAL"


def test_subscribers_cannot_share_one_key_digest():
    digest = hashlib.sha256(KEY.encode()).hexdigest()
    with pytest.raises(ValidationError, match="different CancerInfo key"):
        Settings(NONCOMMERCIAL_SUBSCRIBER_KEYS={"alice": digest, "bob": digest})


def test_noncommercial_access_and_revocation_across_public_surfaces(client, db_session, gate_data, monkeypatch, approved_headers):
    doc, record, fact, link, citation, version = gate_data
    review(doc)
    # Synthetic WHO provenance, never a review of a real WHO page.
    doc.source_id = link.source_id = citation.source_id = "who-global"
    db_session.flush()
    assert_withheld(client)
    approve_test_who_fact(db_session, doc, record, link)
    client.headers.update(approved_headers)
    result = client.get("/v1/cancers/gate-cancer/symptoms")
    assert len(result.json()["data"]["records"]) == 1
    assert not result.json()["data"]["items"]  # WHO consensus has no fact-level linkage
    assert result.headers["Cache-Control"] == "private, no-store"
    assert "X-API-Key" in result.headers["Vary"]
    assert client.get("/v1/search?q=gatedneedle").json()["pagination"]["total_records"] == 1
    assert client.get("/v1/coverage?cancer=gate-cancer").json()["data"]["total_content_records"] == 1
    assert len(client.get("/v1/cancers/gate-cancer/sections").json()["data"]) == 1
    # Historical type was not captured; current summary approval cannot clear it.
    assert client.get("/v1/cancers/gate-cancer/versions").json()["data"] == []
    record.content_type = "SOURCE_CONTENT"
    db_session.flush()
    assert client.get("/v1/cancers/gate-cancer/symptoms").json()["data"]["records"] == []
    record.content_type = "STRUCTURED_EXTRACTION"
    doc.noncommercial_redistribution_allowed = False
    db_session.flush()
    assert_withheld(client)
    assert db_session.get(type(record), record.id).content == record.content
    doc.noncommercial_redistribution_allowed = True
    db_session.flush()
    monkeypatch.setattr(settings, "NONCOMMERCIAL_SUBSCRIBER_KEYS", {})
    assert_withheld(client)
    for name in approved_headers:
        client.headers.pop(name)
    assert publication_use.get() == "COMMERCIAL"


def test_commercial_summary_no_longer_requires_storage_rights(client, db_session, gate_data):
    gate_data[0].full_text_storage_allowed = False
    db_session.flush()
    assert len(client.get("/v1/cancers/gate-cancer/symptoms").json()["data"]["records"]) == 1


def test_source_delivery_requires_explicit_type_and_storage_not_summary_permission():
    doc = review(approve_test_document(SimpleNamespace()))
    doc.approved_publication_content_types = ["SOURCE_CONTENT"]
    doc.derived_summary_allowed = False
    assert not evaluate_publication_eligibility(doc, content_type="SOURCE_CONTENT", publication_use="NONCOMMERCIAL")[0]
    doc.full_text_storage_allowed = True
    assert evaluate_publication_eligibility(doc, content_type="SOURCE_CONTENT", publication_use="NONCOMMERCIAL")[0]


def test_restricted_response_does_not_change_next_request_scope(client, db_session, gate_data, approved_headers):
    review(gate_data[0])
    db_session.flush()
    restricted = client.get("/v1/cancers/gate-cancer/symptoms", headers=approved_headers)
    assert len(restricted.json()["data"]["records"]) == 1
    source = restricted.json()["data"]["records"][0]["sources"][0]
    assert source["noncommercial_redistribution_allowed"] is True
    assert source["commercial_redistribution_allowed"] is False
    assert source["approved_publication_content_types"] == ["STRUCTURED_EXTRACTION", "DERIVED_SUMMARY"]
    assert_withheld(client)

@pytest.mark.asyncio
async def test_overlapping_subscribers_get_their_own_fact_response(db_session, gate_data, approved_headers, monkeypatch):
    review(gate_data[0])
    db_session.flush()
    # Both requests enter the middleware before either reads the same fact.
    barrier = asyncio.Barrier(2)
    session_lock = asyncio.Lock()

    async def shared_fixture_session():
        await asyncio.wait_for(barrier.wait(), timeout=5)
        async with session_lock:
            yield db_session

    monkeypatch.setitem(app.dependency_overrides, get_db, shared_fixture_session)
    url = "/v1/facts?ids=gate-record"
    other_subscriber = {**approved_headers, "X-RapidAPI-User": "bob"}
    async with httpx.AsyncClient(transport=httpx.ASGITransport(app=app), base_url="http://test") as client:
        approved, ordinary = await asyncio.gather(
            client.get(url, headers=approved_headers), client.get(url, headers=other_subscriber),
        )
    assert approved.status_code == ordinary.status_code == 200
    assert len(approved.json()["data"]) == 1
    assert ordinary.json()["data"] == []
    assert approved.headers["X-Publication-Use"] == "NONCOMMERCIAL"
    assert ordinary.headers["X-Publication-Use"] == "COMMERCIAL"
    for response in (approved, ordinary):
        assert response.headers["Cache-Control"] == "private, no-store"
        assert {"x-api-key", "x-rapidapi-user", "x-rapidapi-proxy-secret"} <= {
            name.strip().lower() for name in response.headers["vary"].split(",")
        }

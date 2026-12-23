"""Limited-corpus launch behavior on disposable databases.

Supported profiles must be distinguishable from taxonomy-only entries,
jurisdiction signals must follow publication rules, and the administrator
key must confer no publication approval. Synthetic fixtures only.
"""
import pytest
from sqlalchemy import event

from test_public_contract import db_session  # noqa: F401: parametrized database fixture
from publication_support import add_public_document
from app.core.constants import CANONICAL_CATEGORIES
from app.repositories.coverage_repo import CoverageRepository
from scripts.export_coverage_matrix import coverage_rows
from app.core.config import settings
from app.core.publication_access import approved_use
from app.models import Cancer, ContentRecord, ContentSource, SourceDocument


@pytest.fixture
def scope_data(db_session):
    supported = Cancer(id="scope-supported", slug="scope-supported",
                       canonical_name="Scope Supported")
    taxonomy_only = Cancer(id="scope-taxonomy-only", slug="scope-taxonomy-only",
                           canonical_name="Scope Taxonomy Only")
    db_session.add_all([supported, taxonomy_only])
    db_session.flush()
    doc = add_public_document(db_session, "nci-us", "https://example.invalid/scope-us", "US")
    record = ContentRecord(id="scope-record", canonical_cancer_id=supported.id,
                           category="symptoms", content="scopeneedle synthetic record",
                           country_code="US", jurisdiction_scope="COUNTRY",
                           audience="patient")
    nl_record = ContentRecord(id="scope-nl-record", canonical_cancer_id=supported.id,
                              category="statistics", content="scopeneedle synthetic statistic",
                              country_code="NL", jurisdiction_scope="COUNTRY",
                              audience="patient")
    db_session.add_all([record, nl_record])
    db_session.flush()
    db_session.add_all([
        ContentSource(content_record_id=record.id, source_id=doc.source_id,
                      source_url=doc.original_url, source_document=doc),
        ContentSource(content_record_id=nl_record.id, source_id=doc.source_id,
                      source_url=doc.original_url, source_document=doc),
    ])
    # Restricted-only jurisdiction: stored but never published.
    restricted_doc = SourceDocument(
        source_id="nci-us", original_url="https://example.invalid/scope-zz",
        canonical_url="https://example.invalid/scope-zz", title="Restricted",
        country_code="GLOBAL", content_hash="1" * 64,
        publication_status="REVIEW_REQUIRED")
    db_session.add(restricted_doc)
    db_session.flush()
    restricted = ContentRecord(id="scope-restricted", canonical_cancer_id=supported.id,
                               category="symptoms", content="scopeneedle restricted",
                               country_code="ZZ", jurisdiction_scope="COUNTRY",
                               audience="patient")
    db_session.add(restricted)
    db_session.flush()
    db_session.add(ContentSource(content_record_id=restricted.id, source_id="nci-us",
                                 source_url=restricted_doc.original_url,
                                 source_document=restricted_doc))
    db_session.flush()
    yield supported, taxonomy_only
    db_session.rollback()


def find_cancer(items, slug):
    return next(item for item in items if item["slug"] == slug)


def test_cancer_list_marks_taxonomy_only_entries(client, scope_data):
    items = client.get("/v1/cancers?limit=100").json()["data"]
    assert find_cancer(items, "scope-supported")["has_published_content"] is True
    assert find_cancer(items, "scope-taxonomy-only")["has_published_content"] is False


def test_coverage_counts_only_supported_cancers(client, scope_data):
    supported = client.get("/v1/coverage?cancer=scope-supported").json()["data"]
    assert supported["total_cancers"] == 1
    assert supported["supported_cancers"] == 1
    assert supported["total_content_records"] == 2
    taxonomy_only = client.get("/v1/coverage?cancer=scope-taxonomy-only").json()["data"]
    assert taxonomy_only["total_cancers"] == 1
    assert taxonomy_only["supported_cancers"] == 0
    assert taxonomy_only["total_content_records"] == 0


def test_countries_follow_publication_rules_and_include_published_codes(client, scope_data):
    codes = {entry["code"]: entry for entry in client.get("/v1/countries").json()["data"]}
    assert codes["US"]["has_active_records"] is True
    assert codes["NL"]["has_active_records"] is True
    assert codes["NL"]["name"] == "Netherlands"
    assert "ZZ" not in codes


def test_admin_key_confers_no_publication_approval(monkeypatch):
    from starlette.datastructures import Headers
    monkeypatch.setattr(settings, "NONCOMMERCIAL_SUBSCRIBER_KEYS", {})
    monkeypatch.setattr(settings, "ADMIN_API_KEY", "a" * 40)
    assert approved_use(Headers({"X-API-Key": "a" * 40})) == "COMMERCIAL"


def test_categories_catalog_does_not_promise_populated_content():
    from app.main import app
    spec = app.openapi()
    description = spec["paths"]["/v1/categories"]["get"]["description"]
    assert "taxonomy" in description.lower()
    assert "supported by" not in description.lower()


def test_coverage_loads_citations_in_bulk(db_session, scope_data):
    lazy_loads = []

    def track_load(state):
        if state.is_relationship_load and state.lazy_loaded_from is not None:
            lazy_loads.append(str(state.loader_strategy_path))

    db_session.expire_all()
    event.listen(db_session, "do_orm_execute", track_load)
    try:
        result = CoverageRepository(db_session).get_coverage("scope-supported")
    finally:
        event.remove(db_session, "do_orm_execute", track_load)
    assert result["total_content_records"] == 2
    assert lazy_loads == []


@pytest.mark.parametrize("scope", ["COMMERCIAL", "NONCOMMERCIAL"])
def test_matrix_counts_visible_records_and_includes_empty_categories(db_session, scope_data, scope):
    rows = coverage_rows(db_session, scope)
    supported = [row for row in rows if row[1] == "scope-supported"]
    assert {row[2] for row in supported} == set(CANONICAL_CATEGORIES)
    # The fixture grants commercial use only.
    expected = [
        (scope, "scope-supported", "statistics", "NL", "nci-us", 1),
        (scope, "scope-supported", "symptoms", "US", "nci-us", 1),
    ]
    assert sorted(row for row in supported if row[-1]) == (expected if scope == "COMMERCIAL" else [])
    taxonomy_only = [row for row in rows if row[1] == "scope-taxonomy-only"]
    assert len(taxonomy_only) == len(CANONICAL_CATEGORIES)
    assert all(row[3:] == ("", "", 0) for row in taxonomy_only)

"""Ingestion identity regressions on disposable databases (CIAPI-L005/L007/L009).

Synthetic fixtures only; the committed corpus is never touched. Each test
cleans up the rows it creates so the shared SQLite session stays pristine.
"""
import asyncio
import json
from unittest.mock import AsyncMock, patch

import pytest

from app.core.config import settings

from test_public_contract import db_session  # noqa: F401: parametrized database fixture
from app.ingestion.pipeline import run_ingestion_for_source
from app.models import (Cancer, ContentRecord, ContentSource, ContentVersion,
                        IngestionJob, SourceDocument)
from app.sources.adapters.nci import NCIAdapter
from app.sources.base import NormalizedDocument, NormalizedSection


@pytest.fixture
def identity_data(db_session):
    created = {"cancers": set(), "docs": set(), "jobs": set()}
    existing_jobs = {row[0] for row in db_session.query(IngestionJob.id).all()}
    db_session.flush()
    yield db_session, created
    db = db_session
    try:
        for slug in created["cancers"]:
            for cancer in db.query(Cancer).filter(Cancer.slug == slug).all():
                db.delete(cancer)
        for url in created["docs"]:
            for doc in db.query(SourceDocument).filter(
                    SourceDocument.original_url == url).all():
                db.delete(doc)
        for job in db.query(IngestionJob).all():
            if job.id not in existing_jobs:
                db.delete(job)
        db.commit()
    except Exception:
        db.rollback()


def run_ingest(db, source_id, targets, payloads, parse=None):
    adapter = NCIAdapter()
    adapter.discover_urls = AsyncMock(return_value=targets)
    adapter.fetch_url = AsyncMock(side_effect=AssertionError("External HTTP forbidden"))
    if parse is not None:
        adapter.parse_document = parse
    with patch("app.ingestion.pipeline.get_adapter", return_value=adapter):
        result = asyncio.run(run_ingestion_for_source(source_id, db, mock_payloads=payloads))
    adapter.fetch_url.assert_not_called()
    return result


def test_second_source_cannot_overwrite_first_source_record(identity_data):
    db, created = identity_data
    slug = "identity-cross-source"
    created["cancers"].add(slug)
    target = {"url": "https://example.invalid/identity-a",
              "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    created["docs"].add(target["url"])
    html_a = "<h1>Identity</h1><h2>Symptoms</h2><p>NCI symptoms text.</p>"
    first = run_ingest(db, "nci-us", [target], {target["url"]: html_a})
    assert first["status"] == "SUCCESS", first
    assert first["records_created"] == 1, first

    html_b = "<h1>Identity</h1><h2>Symptoms</h2><p>NHS symptoms text.</p>"
    second = run_ingest(db, "nhs-uk", [target], {target["url"]: html_b})
    assert second["status"] == "SUCCESS", second
    assert second["records_created"] == 1, second
    assert second["records_updated"] == 0, second

    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    records = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).all()
    assert len(records) == 2
    by_source = {rec.sources[0].source_id: rec for rec in records}
    assert set(by_source) == {"nci-us", "nhs-uk"}
    assert by_source["nci-us"].content == "NCI symptoms text."
    assert by_source["nhs-uk"].content == "NHS symptoms text."
    assert by_source["nci-us"].sources[0].source_url == target["url"]
    assert by_source["nhs-uk"].sources[0].source_url == target["url"]
    # The first source keeps exactly one version; no cross-source update.
    assert db.query(ContentVersion).filter(
        ContentVersion.content_record_id == by_source["nci-us"].id).count() == 1


def test_content_and_citation_change_atomically_with_snapshot(identity_data):
    db, created = identity_data
    slug = "identity-atomic"
    created["cancers"].add(slug)
    target = {"url": "https://example.invalid/identity-b",
              "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    created["docs"].add(target["url"])
    run_ingest(db, "nci-us", [target],
               {target["url"]: "<h1>Identity</h1><h2>Symptoms</h2><p>First text.</p>"})
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    assert record.version_number == 1

    updated = run_ingest(db, "nci-us", [target],
                         {target["url"]: "<h1>Identity</h1><h2>Symptoms</h2><p>Second text.</p>"})
    assert updated["records_updated"] == 1, updated
    assert updated["records_created"] == 0, updated
    db.refresh(record)
    assert record.content == "Second text."
    assert record.version_number == 2
    link = db.query(ContentSource).filter(
        ContentSource.content_record_id == record.id).one()
    assert link.quote_snippet == "Second text."
    versions = db.query(ContentVersion).filter(
        ContentVersion.content_record_id == record.id).order_by(
        ContentVersion.version_number).all()
    assert [v.version_number for v in versions] == [1, 2]
    snapshot = json.loads(versions[1].change_reason)
    assert snapshot["document_id"] == link.source_document_id
    assert snapshot["source_id"] == "nci-us"
    assert snapshot["url"] == link.source_url
    assert snapshot["content_type"] == record.content_type
    assert snapshot["previous_provenance"]["quote"] == "First text."
    assert versions[1].content == "Second text."


def test_duplicate_section_identity_fails_document_without_writes(identity_data):
    db, created = identity_data
    slug = "identity-duplicate"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-c"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}

    def duplicate_parse(html_content, url, cancer_slug, source_cancer_name, metadata=None):
        return NormalizedDocument(
            source_id="nci-us", original_url=url, canonical_url=url,
            title="Dup", cancer_slug=cancer_slug,
            source_cancer_name=source_cancer_name, language="en",
            country_code="US", jurisdiction_scope="COUNTRY",
            content_hash="0" * 64,
            sections=[
                NormalizedSection(category="symptoms", subcategory="Same",
                                  content="First.", audience="patient",
                                  source_url=url),
                NormalizedSection(category="symptoms", subcategory="Same",
                                  content="Second.", audience="patient",
                                  source_url=url),
            ])

    result = run_ingest(db, "nci-us", [target], {url: "<p>x</p>"}, parse=duplicate_parse)
    assert result["status"] == "PARTIAL_SUCCESS", result
    assert result["records_created"] == 0, result
    assert result["parser_failures"] == 1, result
    job = db.query(IngestionJob).filter(IngestionJob.id == result["job_id"]).one()
    assert "duplicate" in json.dumps(job.error_details).lower()
    assert db.query(Cancer).filter(Cancer.slug == slug).count() == 0
    assert db.query(SourceDocument).filter(SourceDocument.original_url == url).count() == 0


def test_failed_document_rolls_back_without_retiring_valid_content(identity_data):
    db, created = identity_data
    slug = "identity-partial"
    created["cancers"].add(slug)
    good = {"url": "https://example.invalid/identity-d1",
            "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    bad = {"url": "https://example.invalid/identity-d2",
           "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    created["docs"].update([good["url"], bad["url"]])

    def flaky_parse(html_content, url, cancer_slug, source_cancer_name, metadata=None):
        if url == bad["url"]:
            raise RuntimeError("synthetic parser failure")
        return NCIAdapter().parse_document(
            html_content=html_content, url=url, cancer_slug=cancer_slug,
            source_cancer_name=source_cancer_name)

    result = run_ingest(db, "nci-us", [good, bad],
                        {good["url"]: "<h1>I</h1><h2>Symptoms</h2><p>Kept text.</p>",
                         bad["url"]: "<h1>I</h1><h2>Symptoms</h2><p>Lost text.</p>"},
                        parse=flaky_parse)
    assert result["status"] == "PARTIAL_SUCCESS", result
    assert result["records_created"] == 1, result
    assert result["parser_failures"] == 1, result
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    records = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).all()
    assert len(records) == 1
    assert records[0].content == "Kept text."
    assert records[0].active is True
    assert db.query(SourceDocument).filter(
        SourceDocument.original_url == bad["url"]).count() == 0


def test_unknown_publisher_date_stays_null(identity_data):
    db, created = identity_data
    slug = "identity-dates"
    created["cancers"].add(slug)
    target = {"url": "https://example.invalid/identity-e",
              "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    created["docs"].add(target["url"])
    run_ingest(db, "nci-us", [target],
               {target["url"]: "<h1>Identity</h1><h2>Symptoms</h2><p>Dated text.</p>"})
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    link = db.query(ContentSource).filter(
        ContentSource.content_record_id == record.id).one()
    assert link.source_updated_at is None
    assert link.retrieved_at is not None


def test_admin_ingest_is_disabled_in_production(client, monkeypatch):
    from app.api.v1.endpoints import admin

    async def forbidden(*args, **kwargs):
        raise AssertionError("Production ingestion must not run")

    monkeypatch.setattr(admin, "run_ingestion_for_source", forbidden)
    monkeypatch.setattr(settings, "ENVIRONMENT", "production")
    try:
        response = client.post(
            "/v1/admin/ingest", json={"source_id": "nci-us"},
            headers={"X-Admin-Key": settings.ADMIN_API_KEY})
    finally:
        monkeypatch.setattr(settings, "ENVIRONMENT", "development")
    assert response.status_code == 403
    assert response.json()["error"]["code"] == "HTTP_ERROR"


def test_admin_ingest_stays_available_for_controlled_testing(client, monkeypatch):
    from app.api.v1.endpoints import admin

    async def fake_run(source_id, db):
        assert source_id == "nci-us"
        return {"job_id": "test-job", "status": "SUCCESS"}

    monkeypatch.setattr(admin, "run_ingestion_for_source", fake_run)
    response = client.post(
        "/v1/admin/ingest", json={"source_id": "nci-us"},
        headers={"X-Admin-Key": settings.ADMIN_API_KEY})
    assert response.status_code == 200
    assert response.json()["data"]["status"] == "SUCCESS"


def test_unchanged_reingest_creates_no_duplicates(identity_data):
    db, created = identity_data
    slug = "identity-idempotent"
    created["cancers"].add(slug)
    target = {"url": "https://example.invalid/identity-f",
              "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    created["docs"].add(target["url"])
    html = "<h1>Identity</h1><h2>Symptoms</h2><p>Stable text.</p>"
    first = run_ingest(db, "nci-us", [target], {target["url"]: html})
    assert first["records_created"] == 1, first
    second = run_ingest(db, "nci-us", [target], {target["url"]: html})
    assert second["status"] == "SUCCESS", second
    assert second["records_created"] == 0, second
    assert second["records_updated"] == 0, second
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    assert db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).count() == 1

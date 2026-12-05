"""Ingestion identity regressions on disposable databases (CIAPI-L005/L007/L009).

Synthetic fixtures only; the committed corpus is never touched. Each test
cleans up the rows it creates so the shared SQLite session stays pristine.
"""
import asyncio
import json
from datetime import datetime
from unittest.mock import AsyncMock, patch

import pytest

from app.core.config import settings

from test_public_contract import db_session  # noqa: F401: parametrized database fixture
from publication_support import approve_test_document
from app.core.publication_access import publication_use
from app.ingestion.pipeline import run_ingestion_for_source
from app.models import (Cancer, ContentRecord, ContentSource, ContentVersion,
                        IngestionJob, SourceDocument, SourceHealth)
from app.repositories.publication import PublicEvidence
from app.sources.adapters.nci import NCIAdapter
from app.sources.base import NormalizedDocument, NormalizedSection


@pytest.fixture
def identity_data(db_session):
    created = {"cancers": set(), "docs": set(), "jobs": set()}
    existing_jobs = {row[0] for row in db_session.query(IngestionJob.id).all()}
    db_session.flush()
    yield db_session, created
    db = db_session
    if db.get_bind().dialect.name == "postgresql":
        # The PostgreSQL fixture drops its dedicated database after each test.
        return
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


def run_ingest(db, source_id, targets, payloads, parse=None, fetch=None):
    adapter = NCIAdapter()
    adapter.discover_urls = AsyncMock(return_value=targets)
    if fetch is None:
        adapter.fetch_url = AsyncMock(side_effect=AssertionError("External HTTP forbidden"))
    else:
        adapter.fetch_url = AsyncMock(return_value=fetch)
    if parse is not None:
        adapter.parse_document = parse
    with patch("app.ingestion.pipeline.get_adapter", return_value=adapter):
        result = asyncio.run(run_ingestion_for_source(source_id, db, mock_payloads=payloads))
    if fetch is None:
        adapter.fetch_url.assert_not_called()
    return result


def make_section(category, content, subcategory=None, audience="patient", url=None):
    return NormalizedSection(category=category, subcategory=subcategory,
                             content=content, audience=audience, source_url=url)


def make_document(url, slug, sections, country="US"):
    return NormalizedDocument(
        source_id="nci-us", original_url=url, canonical_url=url, title="Synthetic",
        cancer_slug=slug, source_cancer_name="Synthetic", language="en",
        country_code=country, jurisdiction_scope="COUNTRY", content_hash="0" * 64,
        sections=sections)


def fixed_parse(document):
    def parse(html_content, url, cancer_slug, source_cancer_name, metadata=None):
        return document
    return parse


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
    assert result["status"] == "FAILED", result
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

    missing = {**bad, "url": "https://example.invalid/unavailable?private=fixture"}
    result = run_ingest(db, "nci-us", [good, bad, missing],
                        {good["url"]: "<h1>I</h1><h2>Symptoms</h2><p>Kept text.</p>",
                         bad["url"]: "<h1>I</h1><h2>Symptoms</h2><p>Lost text.</p>"},
                        parse=flaky_parse, fetch=(None, None, None))
    assert result["status"] == "PARTIAL_SUCCESS", result
    assert db.get(IngestionJob, result["job_id"]).error_details == {
        "errors": [
            {"target_index": 2, "error": "document_parse_failed"},
            {"target_index": 3, "error": "fetch_failed_or_empty"},
        ]
    }
    assert db.query(SourceHealth).filter_by(source_id="nci-us").one().alert_status == "DEGRADED"
    assert result["pages_discovered"] == 3
    assert result["pages_retrieved"] == 2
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
    assert link.last_verified_at is None


@pytest.mark.parametrize("source", ["nci-us", "nhs-uk", "who-global", "cancer-australia"])
def test_adapter_keeps_publisher_dates_distinct(source):
    from app.sources.registry import get_adapter

    adapter = get_adapter(source)
    try:
        html = "<h1>Fixture</h1><h2>Symptoms</h2><p>Example.</p>"
        args = (html, "https://example.invalid/date", "date-test", "Fixture")
        doc = adapter.parse_document(*args, metadata={
            "updated_at": "2026-10-01T08:00:00-05:00", "published_at": "2025-02-04",
        })
        assert doc.source_updated_at == datetime(2026, 10, 1, 13)
        assert doc.published_at == datetime(2025, 2, 4)
        unknown = adapter.parse_document(*args, metadata={"updated_at": "date unavailable"})
        assert unknown.source_updated_at is None and unknown.published_at is None
    finally:
        asyncio.run(adapter.close())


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


def test_same_category_sections_resolve_to_independent_records(identity_data):
    db, created = identity_data
    slug = "identity-multi-section"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-g"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    first = run_ingest(db, "nci-us", [target], {url: "<p>v1</p>"}, parse=fixed_parse(
        make_document(url, slug, [
            make_section("symptoms", "Lumps v1.", subcategory="Lumps"),
            make_section("symptoms", "Skin v1.", subcategory="Skin changes"),
        ])))
    assert first["status"] == "SUCCESS", first
    assert first["records_created"] == 2, first
    second = run_ingest(db, "nci-us", [target], {url: "<p>v2</p>"}, parse=fixed_parse(
        make_document(url, slug, [
            make_section("symptoms", "Lumps v2.", subcategory="Lumps"),
            make_section("symptoms", "Skin v2.", subcategory="Skin changes"),
        ])))
    assert second["records_created"] == 0, second
    assert second["records_updated"] == 2, second
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    records = {rec.subcategory: rec for rec in db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id)}
    assert set(records) == {"Lumps", "Skin changes"}
    assert records["Lumps"].content == "Lumps v2."
    assert records["Skin changes"].content == "Skin v2."
    assert records["Lumps"].sources[0].source_url == url
    assert records["Skin changes"].sources[0].source_url == url


def test_audience_distinguishes_same_section_identity(identity_data):
    db, created = identity_data
    slug = "identity-audience"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-h"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    first = run_ingest(db, "nci-us", [target], {url: "<p>v1</p>"}, parse=fixed_parse(
        make_document(url, slug, [
            make_section("symptoms", "Patient v1.", subcategory="General", audience="patient"),
            make_section("symptoms", "Clinical v1.", subcategory="General",
                         audience="health_professionals"),
        ])))
    assert first["records_created"] == 2, first
    second = run_ingest(db, "nci-us", [target], {url: "<p>v2</p>"}, parse=fixed_parse(
        make_document(url, slug, [
            make_section("symptoms", "Patient v2.", subcategory="General", audience="patient"),
            make_section("symptoms", "Clinical v2.", subcategory="General",
                         audience="health_professionals"),
        ])))
    assert second["records_created"] == 0, second
    assert second["records_updated"] == 2, second
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    records = {rec.audience: rec for rec in db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id)}
    assert records["patient"].content == "Patient v2."
    assert records["health_professionals"].content == "Clinical v2."


def test_null_legacy_identity_adopted_only_for_default_section(identity_data):
    db, created = identity_data
    slug = "identity-null-adopt"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-i"
    created["docs"].add(url)
    cancer = Cancer(slug=slug, canonical_name="Identity Cancer")
    db.add(cancer)
    db.flush()
    doc = SourceDocument(source_id="nci-us", original_url=url, canonical_url=url,
                         title="Legacy", country_code="US", content_hash="9" * 64)
    db.add(doc)
    db.flush()
    record = ContentRecord(canonical_cancer_id=cancer.id, category="symptoms",
                           subcategory=None, content="Legacy text.", country_code="US",
                           audience=None)
    db.add(record)
    db.flush()
    db.add(ContentSource(content_record_id=record.id, source_id="nci-us",
                         source_url=url, source_document=doc))
    db.commit()
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    result = run_ingest(db, "nci-us", [target], {url: "<p>v2</p>"}, parse=fixed_parse(
        make_document(url, slug, [make_section("symptoms", "Adopted text.")])))
    assert result["records_created"] == 0, result
    assert result["records_updated"] == 1, result
    db.refresh(record)
    assert record.content == "Adopted text."
    assert record.subcategory == "symptoms"
    assert record.audience == "patient"


def test_specialized_section_does_not_match_null_legacy_identity(identity_data):
    db, created = identity_data
    slug = "identity-null-specialized"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-j"
    created["docs"].add(url)
    cancer = Cancer(slug=slug, canonical_name="Identity Cancer")
    db.add(cancer)
    db.flush()
    doc = SourceDocument(source_id="nci-us", original_url=url, canonical_url=url,
                         title="Legacy", country_code="US", content_hash="9" * 64)
    db.add(doc)
    db.flush()
    legacy = ContentRecord(canonical_cancer_id=cancer.id, category="symptoms",
                           subcategory=None, content="Legacy text.", country_code="US",
                           audience=None)
    db.add(legacy)
    db.flush()
    db.add(ContentSource(content_record_id=legacy.id, source_id="nci-us",
                         source_url=url, source_document=doc))
    db.commit()
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    result = run_ingest(db, "nci-us", [target], {url: "<p>v2</p>"}, parse=fixed_parse(
        make_document(url, slug, [make_section("symptoms", "Lumps text.", subcategory="Lumps")])))
    assert result["records_created"] == 1, result
    assert result["records_updated"] == 0, result
    db.refresh(legacy)
    assert legacy.content == "Legacy text."
    assert legacy.subcategory is None
    assert db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).count() == 2


def test_ambiguous_legacy_duplicates_are_refused_without_writes(identity_data):
    db, created = identity_data
    slug = "identity-null-ambiguous"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-k"
    created["docs"].add(url)
    cancer = Cancer(slug=slug, canonical_name="Identity Cancer")
    db.add(cancer)
    db.flush()
    doc = SourceDocument(source_id="nci-us", original_url=url, canonical_url=url,
                         title="Legacy", country_code="US", content_hash="9" * 64)
    db.add(doc)
    db.flush()
    for content in ("Legacy one.", "Legacy two."):
        rec = ContentRecord(canonical_cancer_id=cancer.id, category="symptoms",
                            subcategory=None, content=content, country_code="US",
                            audience=None)
        db.add(rec)
        db.flush()
        db.add(ContentSource(content_record_id=rec.id, source_id="nci-us",
                             source_url=url, source_document=doc))
    db.commit()
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    result = run_ingest(db, "nci-us", [target], {url: "<p>v2</p>"}, parse=fixed_parse(
        make_document(url, slug, [make_section("symptoms", "New text.")])))
    assert result["status"] == "FAILED", result
    assert result["records_created"] == 0, result
    assert result["records_updated"] == 0, result
    contents = sorted(rec.content for rec in db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id))
    assert contents == ["Legacy one.", "Legacy two."]
    assert db.query(ContentVersion).join(
        ContentRecord, ContentVersion.content_record_id == ContentRecord.id).filter(
        ContentRecord.canonical_cancer_id == cancer.id).count() == 0


def test_all_fetch_failed_is_failed_and_preserves_crawl(identity_data):
    db, created = identity_data
    health = db.query(SourceHealth).filter(SourceHealth.source_id == "nci-us").one()
    old = (health.is_reachable, health.last_successful_crawl,
           health.consecutive_failures, health.alert_status)
    marker = datetime(2026, 1, 1)
    health.last_successful_crawl = marker
    health.consecutive_failures = 0
    health.alert_status = "HEALTHY"
    db.commit()
    try:
        target = {"url": "https://example.invalid/identity-l",
                  "cancer_slug": "identity-fetch", "source_cancer_name": "Identity Cancer"}
        result = run_ingest(db, "nci-us", [target], {}, fetch=(None, None, None))
        assert result["status"] == "FAILED", result
        assert result["pages_discovered"] == 1, result
        assert result["pages_retrieved"] == 0, result
        assert result["records_created"] == 0, result
        db.refresh(health)
        assert health.is_reachable is False
        assert health.last_successful_crawl == marker
        assert health.consecutive_failures == 1
        assert health.alert_status == "DEGRADED"
    finally:
        (health.is_reachable, health.last_successful_crawl,
         health.consecutive_failures, health.alert_status) = old
        db.commit()


def test_zero_discovery_succeeds_with_zeros_and_leaves_health(identity_data):
    db, created = identity_data
    health = db.query(SourceHealth).filter(SourceHealth.source_id == "nci-us").one()
    db.refresh(health)
    before = (health.is_reachable, health.last_successful_crawl,
              health.consecutive_failures, health.alert_status, health.last_check)
    result = run_ingest(db, "nci-us", [], {})
    assert result["status"] == "SUCCESS", result
    assert result["pages_discovered"] == 0, result
    assert result["pages_retrieved"] == 0, result
    assert result["records_created"] == 0, result
    assert result["parser_failures"] == 0, result
    db.refresh(health)
    assert (health.is_reachable, health.last_successful_crawl,
            health.consecutive_failures, health.alert_status) == before[:4]
    assert health.last_check >= before[4]


@pytest.mark.parametrize("failed_commit, committed", [(3, 0), (4, 1)])
def test_commit_failure_rolls_back_and_retry_recovers(identity_data, monkeypatch, failed_commit, committed):
    db, created = identity_data
    slug = "identity-retry"
    created["cancers"].add(slug)
    targets = [
        {"url": "https://example.invalid/identity-m1",
         "cancer_slug": slug, "source_cancer_name": "Identity Cancer"},
        {"url": "https://example.invalid/identity-m2",
         "cancer_slug": slug, "source_cancer_name": "Identity Cancer"},
    ]
    created["docs"].update([t["url"] for t in targets])
    payloads = {targets[0]["url"]: "<h1>I</h1><h2>Symptoms</h2><p>First.</p>",
                targets[1]["url"]: "<h1>I</h1><h2>Symptoms</h2><p>Second.</p>"}
    known_jobs = {row[0] for row in db.query(IngestionJob.id).all()}
    real_commit = db.commit
    calls = {"n": 0}

    def flaky_commit():
        calls["n"] += 1
        if calls["n"] == failed_commit:
            raise RuntimeError("synthetic commit failure")
        return real_commit()

    monkeypatch.setattr(db, "commit", flaky_commit)
    with pytest.raises(RuntimeError, match="synthetic commit failure"):
        run_ingest(db, "nci-us", targets, payloads)
    failed = [job for job in db.query(IngestionJob).all() if job.id not in known_jobs]
    assert len(failed) == 1
    assert failed[0].status == ("PARTIAL_SUCCESS" if committed else "FAILED")
    assert failed[0].error_details == {"errors": [{"error": "ingestion_interrupted"}]}
    assert failed[0].pages_discovered == 2
    assert failed[0].pages_retrieved == committed + 1
    assert failed[0].pages_changed == failed[0].records_created == committed
    assert db.query(SourceHealth).filter_by(source_id="nci-us").one().alert_status == "DEGRADED"
    assert db.query(Cancer).filter(Cancer.slug == slug).count() == committed
    assert db.query(SourceDocument).filter(
        SourceDocument.original_url.in_([t["url"] for t in targets])).count() == committed
    retry = run_ingest(db, "nci-us", targets, payloads)
    assert retry["status"] == "SUCCESS", retry
    assert retry["records_created"] == 2 - committed, retry


def test_hash_shortcut_is_source_scoped(identity_data):
    db, created = identity_data
    slug = "identity-scoped-shortcut"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-n"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    html = "<h1>Identity</h1><h2>Symptoms</h2><p>Shared text.</p>"
    first = run_ingest(db, "nci-us", [target], {url: html})
    assert first["records_created"] == 1, first
    nci_doc = db.query(SourceDocument).filter(
        SourceDocument.source_id == "nci-us", SourceDocument.original_url == url).one()
    marker = datetime(2026, 2, 2)
    nci_doc.last_verified_at = marker
    db.commit()
    second = run_ingest(db, "nhs-uk", [target], {url: html})
    assert second["records_created"] == 1, second
    assert second["records_updated"] == 0, second
    docs = db.query(SourceDocument).filter(SourceDocument.original_url == url).all()
    assert sorted(doc.source_id for doc in docs) == ["nci-us", "nhs-uk"]
    db.refresh(nci_doc)
    assert nci_doc.last_verified_at == marker
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    records = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).all()
    assert len(records) == 2
    assert sorted(rec.sources[0].source_id for rec in records) == ["nci-us", "nhs-uk"]


@pytest.mark.parametrize("other_source_id", ["nci-us", "nhs-uk"])
def test_shared_record_provenance_rejects_document_update(identity_data, other_source_id):
    db, created = identity_data
    slug = "identity-shared-record"
    url = "https://example.invalid/shared-record"
    other_url = "https://example.invalid/shared-record-other"
    created["cancers"].add(slug)
    created["docs"].update([url, other_url])
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    original = run_ingest(db, "nci-us", [target], {
        url: "<h1>Identity</h1><h2>Symptoms</h2><p>Original symptoms.</p>",
    })
    assert original["records_created"] == 1, original
    doc = db.query(SourceDocument).filter_by(original_url=url).one()
    record = db.query(ContentRecord).filter_by(canonical_cancer_id=doc.canonical_cancer_id).one()
    other_doc = SourceDocument(
        source_id=other_source_id, original_url=other_url, title="Other document",
        canonical_cancer_id=doc.canonical_cancer_id, country_code="US", content_hash="1" * 64,
    )
    db.add(other_doc)
    db.flush()
    db.add(ContentSource(
        content_record_id=record.id, source_id=other_source_id,
        source_document_id=other_doc.id, source_url=other_url, quote_snippet="Other evidence.",
    ))
    db.commit()
    original_document = (doc.content_hash, doc.title, doc.last_verified_at)
    original_links = {
        link.id: (link.source_document_id, link.source_url, link.quote_snippet, link.last_verified_at)
        for link in record.sources
    }
    original_version = record.versions[0].change_reason

    result = run_ingest(db, "nci-us", [target], {url: "<p>Changed</p>"}, parse=fixed_parse(
        make_document(url, slug, [
            make_section("treatment", "A new section."),
            make_section("symptoms", "Replacement symptoms.", subcategory="Symptoms"),
        ])))
    assert result["status"] == "FAILED", result
    assert result["parser_failures"] == 1
    assert result["records_created"] == result["records_updated"] == 0
    job = db.get(IngestionJob, result["job_id"])
    assert "Shared record provenance" in job.error_details["errors"][0]["error"]
    assert (doc.content_hash, doc.title, doc.last_verified_at) == original_document
    assert db.query(ContentRecord).filter_by(canonical_cancer_id=doc.canonical_cancer_id).count() == 1
    assert record.content == "Original symptoms."
    assert record.version_number == 1
    assert [version.change_reason for version in record.versions] == [original_version]
    assert {
        link.id: (link.source_document_id, link.source_url, link.quote_snippet, link.last_verified_at)
        for link in record.sources
    } == original_links


@pytest.mark.parametrize("lookup", ["unchanged", "changed", "parsed URL"])
def test_duplicate_source_documents_fail_closed(identity_data, lookup):
    db, created = identity_data
    slug = "identity-duplicate-document"
    url = "https://example.invalid/duplicate-document"
    created["cancers"].add(slug)
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    html = "<h1>Identity</h1><h2>Symptoms</h2><p>Original text.</p>"
    original = run_ingest(db, "nci-us", [target], {url: html})
    assert original["records_created"] == 1, original
    doc = db.query(SourceDocument).filter_by(original_url=url).one()
    duplicate = SourceDocument(
        source_id=doc.source_id, original_url=url, title="Duplicate document",
        canonical_cancer_id=doc.canonical_cancer_id, country_code="US", content_hash=doc.content_hash,
    )
    approve_test_document(duplicate)
    db.add(duplicate)
    db.commit()
    original_documents = {
        row.id: (row.content_hash, row.title, row.last_verified_at, row.publication_status)
        for row in (doc, duplicate)
    }

    parse = None
    if lookup == "parsed URL":
        target = {**target, "url": "https://example.invalid/discovered-url"}
        parse = fixed_parse(make_document(url, slug, [make_section("symptoms", "Changed.")]))
    payload = html if lookup == "unchanged" else html.replace("Original", "Changed")
    result = run_ingest(db, "nci-us", [target], {target["url"]: payload}, parse=parse)
    assert result["status"] == "FAILED", result
    assert result["parser_failures"] == 1
    assert result["records_created"] == result["records_updated"] == 0
    job = db.get(IngestionJob, result["job_id"])
    assert "Duplicate source-document identity" in job.error_details["errors"][0]["error"]
    assert {
        row.id: (row.content_hash, row.title, row.last_verified_at, row.publication_status)
        for row in db.query(SourceDocument).filter_by(original_url=url)
    } == original_documents
    record = db.query(ContentRecord).filter_by(canonical_cancer_id=doc.canonical_cancer_id).one()
    assert record.content == "Original text."
    assert [version.version_number for version in record.versions] == [1]
    assert [(link.source_document_id, link.quote_snippet) for link in record.sources] == [
        (doc.id, "Original text."),
    ]


def test_source_document_assigned_to_another_cancer_fails_closed(identity_data):
    db, created = identity_data
    slug = "identity-document-cancer"
    conflicting_slug = "identity-conflicting-cancer"
    url = "https://example.invalid/document-cancer"
    created["cancers"].update([slug, conflicting_slug])
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    html = "<h1>Identity</h1><h2>Symptoms</h2><p>Original cancer text.</p>"
    original = run_ingest(db, "nci-us", [target], {url: html})
    assert original["records_created"] == 1, original
    doc = db.query(SourceDocument).filter_by(original_url=url).one()
    original_document = (doc.canonical_cancer_id, doc.content_hash, doc.last_verified_at)

    target = {**target, "cancer_slug": conflicting_slug}
    result = run_ingest(db, "nci-us", [target], {url: html})
    assert result["status"] == "FAILED", result
    assert result["parser_failures"] == 1
    job = db.get(IngestionJob, result["job_id"])
    assert "Conflicting source-document cancer identity" in job.error_details["errors"][0]["error"]
    assert (doc.canonical_cancer_id, doc.content_hash, doc.last_verified_at) == original_document
    assert db.query(Cancer).filter_by(slug=conflicting_slug).count() == 0


def test_eligible_document_change_fails_closed_for_review(identity_data):
    db, created = identity_data
    slug = "identity-approved-guard"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-o"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    run_ingest(db, "nci-us", [target],
               {url: "<h1>Identity</h1><h2>Symptoms</h2><p>Approved text.</p>"})
    doc = db.query(SourceDocument).filter(
        SourceDocument.source_id == "nci-us", SourceDocument.original_url == url).one()
    approve_test_document(doc)
    db.commit()
    old_hash, old_title = doc.content_hash, doc.title
    result = run_ingest(db, "nci-us", [target],
                        {url: "<h1>Identity</h1><h2>Symptoms</h2><p>Changed text.</p>"})
    assert result["status"] == "FAILED", result
    assert result["records_created"] == 0, result
    assert result["records_updated"] == 0, result
    job = db.query(IngestionJob).filter(IngestionJob.id == result["job_id"]).one()
    assert "approved_document_changed_upstream_review_required" in json.dumps(job.error_details)
    db.refresh(doc)
    assert doc.publication_status == "ELIGIBLE"
    assert doc.content_hash == old_hash
    assert doc.title == old_title
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    assert record.content == "Approved text."
    assert record.version_number == 1
    assert db.query(ContentVersion).filter(
        ContentVersion.content_record_id == record.id).count() == 1
    link = db.query(ContentSource).filter(
        ContentSource.content_record_id == record.id).one()
    assert link.quote_snippet == "Approved text."


def test_two_updates_produce_monotonic_traceable_history(identity_data):
    db, created = identity_data
    slug = "identity-history"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-p"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    texts = ["History v1.", "History v2.", "History v3."]
    for index, text in enumerate(texts):
        result = run_ingest(db, "nci-us", [target],
                            {url: f"<h1>Identity</h1><h2>Symptoms</h2><p>{text}</p>"})
        job = db.get(IngestionJob, result["job_id"])
        assert job.status == "SUCCESS" and job.end_time is not None
        assert job.records_created == (1 if index == 0 else 0)
        assert job.records_updated == (0 if index == 0 else 1)
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    assert record.version_number == 3
    versions = db.query(ContentVersion).filter(
        ContentVersion.content_record_id == record.id).order_by(
        ContentVersion.version_number).all()
    assert [v.version_number for v in versions] == [1, 2, 3]
    assert [v.content for v in versions] == texts
    assert [v.change_type for v in versions] == ["NEW", "UPDATED", "UPDATED"]
    link = db.query(ContentSource).filter(
        ContentSource.content_record_id == record.id).one()
    snapshots = [json.loads(v.change_reason) for v in versions]
    for snapshot in snapshots:
        assert snapshot["source_id"] == "nci-us"
        assert snapshot["document_id"] == link.source_document_id
        assert snapshot["url"] == url
        assert snapshot["content_type"] == record.content_type
        assert snapshot["attribution"] == link.attribution_text
    assert snapshots[0]["previous_provenance"] is None
    assert snapshots[1]["previous_provenance"]["quote"] == "History v1."
    assert snapshots[2]["previous_provenance"]["quote"] == "History v2."
    assert link.quote_snippet == "History v3."


def test_citation_url_change_bumps_version_and_fails_closed(identity_data):
    db, created = identity_data
    slug = "identity-url-change"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-q"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    run_ingest(db, "nci-us", [target], {url: "<p>v1</p>"}, parse=fixed_parse(
        make_document(url, slug, [make_section("symptoms", "URL v1.", url=url)])))
    moved = "https://example.invalid/identity-q-moved"
    run_ingest(db, "nci-us", [target], {url: "<p>v2</p>"}, parse=fixed_parse(
        make_document(url, slug, [make_section("symptoms", "URL v1.", url=moved)])))
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    assert record.version_number == 2
    link = db.query(ContentSource).filter(
        ContentSource.content_record_id == record.id).one()
    assert link.source_url == moved
    version = db.query(ContentVersion).filter(
        ContentVersion.content_record_id == record.id,
        ContentVersion.version_number == 2).one()
    snapshot = json.loads(version.change_reason)
    assert snapshot["url"] == moved
    assert snapshot["previous_provenance"]["url"] == url
    doc = db.query(SourceDocument).filter(
        SourceDocument.source_id == "nci-us", SourceDocument.original_url == url).one()
    approve_test_document(doc)
    db.flush()
    token = publication_use.set("COMMERCIAL")
    try:
        evidence = PublicEvidence(db)
        assert db.query(ContentRecord).filter(
            ContentRecord.id == record.id, evidence.records()).count() == 0
    finally:
        publication_use.reset(token)


def test_revoked_material_withholds_record_and_history(identity_data):
    db, created = identity_data
    slug = "identity-revoked"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-r"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    run_ingest(db, "nci-us", [target],
               {url: "<h1>Identity</h1><h2>Symptoms</h2><p>Revoked text.</p>"})
    doc = db.query(SourceDocument).filter(
        SourceDocument.source_id == "nci-us", SourceDocument.original_url == url).one()
    approve_test_document(doc)
    db.flush()
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    version = db.query(ContentVersion).filter(
        ContentVersion.content_record_id == record.id).one()
    token = publication_use.set("COMMERCIAL")
    try:
        assert PublicEvidence(db).version(version) is True
        assert db.query(ContentRecord).filter(
            ContentRecord.id == record.id, PublicEvidence(db).records()).count() == 1
        doc.publication_status = "REVIEW_REQUIRED"
        db.flush()
        assert PublicEvidence(db).version(version) is False
        assert db.query(ContentRecord).filter(
            ContentRecord.id == record.id, PublicEvidence(db).records()).count() == 0
    finally:
        publication_use.reset(token)


def test_failed_reingest_leaves_versions_and_provenance_intact(identity_data):
    db, created = identity_data
    slug = "identity-history-guard"
    created["cancers"].add(slug)
    url = "https://example.invalid/identity-s"
    created["docs"].add(url)
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Identity Cancer"}
    run_ingest(db, "nci-us", [target],
               {url: "<h1>Identity</h1><h2>Symptoms</h2><p>Guarded text.</p>"})
    doc = db.query(SourceDocument).filter(
        SourceDocument.source_id == "nci-us", SourceDocument.original_url == url).one()
    old_hash = doc.content_hash
    result = run_ingest(db, "nci-us", [target], {url: "<p>bad</p>"}, parse=fixed_parse(
        make_document(url, slug, [
            make_section("symptoms", "Bad one.", subcategory="Dup"),
            make_section("symptoms", "Bad two.", subcategory="Dup"),
        ])))
    assert result["status"] == "FAILED", result
    db.refresh(doc)
    assert doc.content_hash == old_hash
    cancer = db.query(Cancer).filter(Cancer.slug == slug).one()
    record = db.query(ContentRecord).filter(
        ContentRecord.canonical_cancer_id == cancer.id).one()
    assert record.content == "Guarded text."
    assert record.version_number == 1
    assert db.query(ContentVersion).filter(
        ContentVersion.content_record_id == record.id).count() == 1
    link = db.query(ContentSource).filter(
        ContentSource.content_record_id == record.id).one()
    assert link.quote_snippet == "Guarded text."
    assert link.source_url == url

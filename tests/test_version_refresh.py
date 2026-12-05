"""L009 acceptance against synthetic SQLite and migrated PostgreSQL evidence."""
import asyncio
import json
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime
from threading import Event
from unittest.mock import AsyncMock

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, event
from sqlalchemy.orm import Session

from app.database.session import Base, get_db
from app.ingestion.pipeline import run_ingestion_for_source
from app.ingestion.refresh import refresh_document
from app.ingestion.seed import seed_database
from app.main import app
from app.models import (Cancer, ConsensusFact, ConsensusFactSource, ContentRecord,
                        ContentSource, ContentVersion, SourceDocument)
from app.normalization.hash import compute_content_hash
from app.sources.adapters.nci import NCIAdapter
from app.sources.base import NormalizedDocument, NormalizedSection
from publication_support import approve_test_document
from test_ingestion_identity import identity_data  # noqa: F401
from test_public_contract import db_session  # noqa: F401


@pytest.mark.parametrize("same_payload", [False, True])
def test_concurrent_adapter_ingestion_allocates_versions_once(db_session, tmp_path, monkeypatch, same_payload):
    engine = db_session.get_bind()
    if engine.dialect.name == "sqlite":
        engine = create_engine(f"sqlite:///{tmp_path / 'concurrent.sqlite'}")
        Base.metadata.create_all(engine)
        with Session(engine) as db:
            seed_database(db)

    url = "https://example.invalid/concurrent-versions"
    slug = "concurrent-versions"
    target = {"url": url, "cancer_slug": slug, "source_cancer_name": "Concurrency fixture"}
    adapter = NCIAdapter()
    adapter.discover_urls = AsyncMock(return_value=[target])
    adapter.fetch_url = AsyncMock(side_effect=AssertionError("External HTTP forbidden"))
    adapter.close = AsyncMock()
    monkeypatch.setattr("app.ingestion.pipeline.get_adapter", lambda source_id: adapter)
    first_version_pending = Event()
    second_started = Event()
    second_version_pending = Event()

    def ingest(db, body):
        html = f"<h1>Fixture</h1><h2>Symptoms</h2><p>{body}</p>"
        return asyncio.run(run_ingestion_for_source("nci-us", db, mock_payloads={url: html}))

    def update(body, *, first):
        with Session(engine, autoflush=False) as db:
            @event.listens_for(db, "before_flush")
            def pause_competing_writes(session, *_):
                if not any(isinstance(row, ContentVersion) for row in session.new):
                    return
                if first:
                    first_version_pending.set()
                    assert second_started.wait(10)
                    # Without serialization PostgreSQL can prepare a second
                    # copy of the same version before the first commits.
                    second_version_pending.wait(0.5)
                else:
                    second_version_pending.set()

            if not first:
                second_started.set()
            return ingest(db, body)

    try:
        with Session(engine, autoflush=False) as db:
            assert ingest(db, "Initial text.")["records_created"] == 1
        with ThreadPoolExecutor(max_workers=2) as pool:
            first = pool.submit(update, "First update.", first=True)
            assert first_version_pending.wait(10)
            second = pool.submit(update, "First update." if same_payload else "Second update.", first=False)
            results = [job.result(timeout=15) for job in (first, second)]
        assert [result["status"] for result in results] == ["SUCCESS", "SUCCESS"]
        assert [result["records_updated"] for result in results] == [1, 0 if same_payload else 1]
        with Session(engine) as db:
            record = db.query(ContentRecord).join(Cancer).filter(Cancer.slug == slug).one()
            versions = sorted((version.version_number, version.content) for version in record.versions)
            expected = [(1, "Initial text."), (2, "First update.")]
            if not same_payload:
                expected.append((3, "Second update."))
            assert versions == expected
            assert record.version_number == expected[-1][0]
    finally:
        if engine.dialect.name == "sqlite":
            engine.dispose()
        asyncio.run(adapter.client.aclose())


@pytest.fixture
def refresh_data(identity_data):
    db, _ = identity_data
    slug = "l009-controlled-refresh"
    yield db, identity_data[1], slug
    db.rollback()
    for fact in db.query(ConsensusFact).join(Cancer).filter(Cancer.slug == slug):
        db.delete(fact)
    db.commit()


def test_controlled_refresh_preserves_history_and_invalidates_consensus(refresh_data, monkeypatch):
    db, created, slug = refresh_data
    url = "https://example.invalid/refresh-original"
    moved = "https://example.invalid/refresh-new"
    created["cancers"].add(slug)
    created["docs"].add(url)
    cancer = Cancer(slug=slug, canonical_name="L009 controlled refresh fixture")
    db.add(cancer)
    db.commit()
    cancer_id = cancer.id

    def document(number, citation_url=url, *, include_treatment=False):
        text = f"Synthetic symptoms version {number}."
        sections = [NormalizedSection(category="symptoms", content=text,
                                      quote_snippet=text, source_url=citation_url)]
        if include_treatment:
            sections.append(NormalizedSection(category="treatment", content="Synthetic treatment."))
        return NormalizedDocument(
            source_id="nci-us", original_url=url, canonical_url=citation_url,
            title=f"Source title {number}", cancer_slug=slug, source_cancer_name="Fixture",
            language="en", country_code="US", jurisdiction_scope="COUNTRY",
            content_hash=compute_content_hash(text), sections=sections,
            source_updated_at=datetime(2026, 1, number),
        )

    def manifest():
        records = db.query(ContentRecord).filter_by(canonical_cancer_id=cancer_id).all()
        return {
            "records": len(records), "active_records": sum(record.active for record in records),
            "versions": sum(len(record.versions) for record in records),
            "citations": sum(len(record.sources) for record in records),
        }

    initial = document(1, include_treatment=True)
    assert refresh_document(db, initial) == {"created": 2, "updated": 0, "retired": 0}
    source_doc = db.query(SourceDocument).filter_by(original_url=url).one()
    approve_test_document(source_doc)
    fact = ConsensusFact(cancer_id=cancer_id, category="symptoms", fact_key="refresh-fixture",
                         title="Original consensus")
    db.add(fact)
    db.flush()
    fact_link = ConsensusFactSource(consensus_fact_id=fact.id, source_id="nci-us", source_url=url,
                                   source_document_id=source_doc.id, quote_snippet="Original evidence")
    db.add(fact_link)
    db.commit()
    fact_link_id = fact_link.id

    monkeypatch.setitem(app.dependency_overrides, get_db, lambda: db)
    client = TestClient(app)

    def get_data(suffix):
        response = client.get(f"/v1/cancers/{slug}/{suffix}")
        assert response.status_code == 200, response.json()
        return response.json()["data"]

    before = manifest()
    assert before == {"records": 2, "active_records": 2, "versions": 2, "citations": 2}
    initial_versions = get_data("versions")
    assert sorted(version["content"] for version in initial_versions) == [
        "Synthetic symptoms version 1.", "Synthetic treatment.",
    ]
    assert all(version["version_number"] == 1 for version in initial_versions)
    assert get_data("symptoms")["items"][0]["sign"] == "Original consensus"
    assert refresh_document(db, initial) == {"created": 0, "updated": 0, "retired": 0}
    db.commit()
    assert manifest() == before
    assert fact.active

    assert refresh_document(db, document(2)) == {"created": 0, "updated": 1, "retired": 1}
    db.rollback()
    assert manifest() == before
    assert fact.active
    assert get_data("symptoms")["records"][0]["content"] == "Synthetic symptoms version 1."
    db.commit()

    source_doc.attribution_text = "Updated required attribution"
    source_doc.reuse_restrictions = "Current reuse terms"
    db.flush()
    assert refresh_document(db, document(2)) == {"created": 0, "updated": 1, "retired": 1}
    db.commit()
    assert refresh_document(db, document(3, moved)) == {"created": 0, "updated": 1, "retired": 0}
    db.commit()
    assert manifest() == {"records": 2, "active_records": 1, "versions": 5, "citations": 2}

    category = get_data("symptoms")
    assert category["records"][0]["content"] == "Synthetic symptoms version 3."
    assert not category["items"]
    assert not fact.active
    assert db.get(ConsensusFactSource, fact_link_id).quote_snippet == "Original evidence"
    retired = db.query(ContentRecord).filter_by(canonical_cancer_id=cancer_id, category="treatment").one()
    assert [version.change_type for version in sorted(retired.versions, key=lambda v: v.version_number)] == [
        "NEW", "REMOVED_FROM_SOURCE",
    ]

    versions = sorted(get_data("versions"), key=lambda version: version["version_number"])
    assert [version["version_number"] for version in versions] == [1, 2, 3]
    notices = [version["sources"][0] for version in versions]
    assert [notice["url"] for notice in notices] == [url, url, moved]
    assert [notice["document_title"] for notice in notices] == [f"Source title {n}" for n in (1, 2, 3)]
    assert [notice["source_updated_at"] for notice in notices] == [
        datetime(2026, 1, n).isoformat() for n in (1, 2, 3)
    ]
    assert [notice["copied_at"] for notice in notices] == sorted({notice["copied_at"] for notice in notices})
    assert notices[0]["attribution_text"] != notices[2]["attribution_text"]
    assert notices[0]["required_attribution"] == "Updated required attribution"
    assert all(notice["reuse_conditions"] == "Current reuse terms" for notice in notices)
    stored = db.query(ContentRecord).filter_by(canonical_cancer_id=cancer_id, category="symptoms").one()
    snapshots = [json.loads(version.change_reason) for version in sorted(stored.versions, key=lambda v: v.version_number)]
    assert [snapshot["quote"] for snapshot in snapshots] == [version["content"] for version in versions]
    assert [snapshot["document_id"] for snapshot in snapshots] == [source_doc.id] * 3

    source_doc.publication_status = "REVIEW_REQUIRED"
    db.commit()
    assert get_data("versions") == []
    assert get_data("symptoms")["records"] == []
    assert manifest()["versions"] == 5

"""NCI review scope, deadline, import and delivery regressions on disposable data."""
import copy
from datetime import datetime, timedelta, timezone
from hashlib import sha256
import json
import os
from contextlib import ExitStack
from pathlib import Path

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import Session

from app.database.session import Base
from app.ingestion.reviewed_nci import import_candidates, identifier
from app.models import Cancer, ContentRecord, Source
from app.repositories.publication import PublicEvidence
from app.core.reviewed_nci import NCI_EXCERPT_MODE
from test_publication_gates import gate_data, assert_withheld
from test_public_contract import db_session  # noqa: F401
from test_reviewed_excerpts import approve_excerpt


def nci_review(db, data):
    approve_excerpt(db, data)
    doc, rec, _, link, *_ = data
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    link.retrieved_at = now - timedelta(days=1)
    review = dict(doc.publication_record_reviews[rec.id], mode=NCI_EXCERPT_MODE,
        copied_at=link.retrieved_at.isoformat(), approved_at=now.isoformat(),
        source_verified_at=link.retrieved_at.isoformat(), review_due_at=(now + timedelta(days=29)).isoformat(),
        approval_status="OWNER_APPROVED", owner="Synthetic owner", cancer_id=rec.canonical_cancer_id,
        category=rec.category, audience=rec.audience, country_code=rec.country_code,
        scope_labels=["adult", "synthetic scope"], exact_limits=["Synthetic limits"],
        source_title="Synthetic NCI title", attribution_text="Synthetic National Cancer Institute credit",
        presentation="NCI_PDQ_TEXT_EXCERPT", update_policy="WITHHOLD_AT_REVIEW_DEADLINE")
    doc.original_url = doc.canonical_url = link.source_url = "https://www.cancer.gov/types/synthetic"
    review["source_url"] = link.source_url
    doc.publication_record_reviews = {rec.id: review}
    db.flush()
    return review


def test_nci_labels_and_credit_follow_category_search_facts_and_history(client, db_session, gate_data):
    review = nci_review(db_session, gate_data)
    version = gate_data[-1]
    snapshot = json.loads(version.change_reason)
    snapshot.update(content_type="SOURCE_CONTENT", url=gate_data[3].source_url)
    version.change_reason = json.dumps(snapshot)
    db_session.flush()
    category = client.get("/v1/cancers/gate-cancer/symptoms").json()["data"]["records"][0]
    search = client.get("/v1/search?q=gatedneedle").json()["data"]["results"]
    found = next(item["record"] for item in search if item.get("record"))
    facts = client.get("/v1/facts?ids=gate-record").json()["data"]
    fact = next(item["record"] for item in facts if item.get("record"))
    history = client.get("/v1/cancers/gate-cancer/versions").json()["data"][0]
    for source in (category["sources"][0], found["sources"][0], fact["sources"][0], history["sources"][0]):
        for key in ("attribution_text", "scope_labels", "exact_limits", "presentation", "source_title",
                    "source_verified_at", "review_due_at", "update_policy"):
            assert source[key] == review[key]
        assert source["url"] == gate_data[3].source_url


@pytest.mark.parametrize("field,value", [
    ("review_due_at", "2000-01-01T00:00:00"), ("review_due_at", "invalid"),
    ("scope_labels", []), ("exact_limits", []), ("approval_status", "Pending"),
    ("owner", ""), ("attribution_text", ""), ("cancer_id", "different"),
    ("category", "different"), ("audience", "different"), ("country_code", "different"),
    ("approved_at", "2999-01-01T00:00:00"), ("update_policy", "AUTO_REPLACE"),
    ("presentation", "COMPLETE_PDQ_SUMMARY"),
])
def test_nci_expiry_or_scope_damage_withholds_everywhere(client, db_session, gate_data, field, value):
    review = nci_review(db_session, gate_data)
    review[field] = value
    gate_data[0].publication_record_reviews = {gate_data[1].id: review}
    db_session.flush()
    assert_withheld(client)


@pytest.fixture(params=["sqlite"] + (["postgresql"] if os.environ.get("POSTGRES_TEST_URL") else []))
def import_case(tmp_path, request):
    """Synthetic text only; the real corpus and eligible passages are never used."""
    manifest = json.loads((Path(__file__).resolve().parents[1] / "policies/nci-l012-batch-01.json").read_text())
    manifest["owner"] = "Synthetic owner"
    now = datetime.now(timezone.utc).replace(tzinfo=None)
    manifest["approved_at"] = now.isoformat()
    for c in manifest["candidates"]:
        for role in ("original", "eligible"):
            text = f"Synthetic {role} {c['candidate_id']}"
            name = f"{c['candidate_id']}-{role}.txt"
            (tmp_path / name).write_text(text)
            c[role + "_file"] = name
            c[role + "_sha256"] = sha256(text.encode()).hexdigest()
        c["retrieved_at"] = c["source_verified_at"] = (now - timedelta(days=1)).isoformat()
        c["review_due_at"] = (now + timedelta(days=29)).isoformat()
    with ExitStack() as stack:
        if request.param == "postgresql":
            from db_support import disposable_postgres
            from alembic import command
            from app.database.migration_check import get_alembic_config, set_alembic_url_safe
            url = stack.enter_context(disposable_postgres(os.environ["POSTGRES_TEST_URL"]))
            cfg = get_alembic_config()
            set_alembic_url_safe(cfg, url)
            command.upgrade(cfg, "head")
        else:
            url = "sqlite:///" + str(tmp_path / "disposable.db")
        engine = create_engine(url)
        stack.callback(engine.dispose)
        if request.param == "sqlite":
            Base.metadata.create_all(engine)
        db = stack.enter_context(Session(engine))
        db.add(Source(id="nci-us", organization_name="Synthetic", source_name="Synthetic", base_url="https://example.invalid",
            country_code="US", source_type="synthetic", trust_tier="synthetic", authority_type="synthetic",
            license_type="synthetic", license_status="synthetic", active=True))
        for slug in ("brain-cns-cancer", "penile-cancer"):
            db.add(Cancer(id=slug, slug=slug, canonical_name=slug))
        db.commit()
        yield db, manifest, tmp_path


def test_import_is_append_only_repeat_safe_and_rollback_safe(import_case):
    db, manifest, root = import_case
    result = import_candidates(db, manifest, root)
    assert result["record_count"] == 4
    db.rollback()
    assert db.query(ContentRecord).count() == 0
    result = import_candidates(db, manifest, root)
    db.commit()
    assert import_candidates(db, manifest, root)["created_objects"] == 0
    assert db.query(ContentRecord).count() == 4
    db.get(ContentRecord, result["record_ids"][0]).content = "changed"
    db.flush()
    with pytest.raises(ValueError, match="differs"):
        import_candidates(db, manifest, root)


@pytest.mark.parametrize("damage", ["hash", "url", "category", "expiry", "pending"])
def test_import_rejects_bad_evidence_and_rolls_back_entire_batch(import_case, damage):
    db, manifest, root = import_case
    manifest = copy.deepcopy(manifest)
    c = manifest["candidates"][-1]
    if damage == "hash": c["eligible_sha256"] = "0" * 64
    elif damage == "url": c["source_url"] += "/unreviewed"
    elif damage == "category": c["category"] = "symptoms"
    elif damage == "expiry": c["review_due_at"] = "2000-01-01T00:00:00"
    else: manifest["approval_status"] = "Pending"
    with pytest.raises(ValueError):
        import_candidates(db, manifest, root)
    db.commit()
    assert db.query(ContentRecord).count() == 0

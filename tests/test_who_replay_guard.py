"""Reconciled WHO replay guard: synthetic fixtures only, no private inputs.

A raw package replay must never silently resurrect deleted facts,
reactivate replaced originals, or reset an exact approval/withheld status.
Until a reviewed package can be told apart from a stale one, run_import
refuses to mutate a reconciled dataset. Raw (unreconciled) imports keep
their existing behaviour.
"""
from datetime import datetime

import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.core.publication_access import publication_use
from app.core.who_record_rights import review_snapshot, reviewed_who_fact
from app.ingestion.who_import import run_import, run_who_withdrawal
from app.repositories.content_repo import ContentRepository
from app.repositories.search_repo import SearchRepository
from app.models import (Cancer, ContentRecord, ContentSource, ContentVersion,
                        Source, SourceDocument, WhoFactProvenance)
from app.repositories.publication import PublicEvidence
from test_migrations import test_db_url  # noqa: F401: disposable dialect fixture

URL_A = "https://www.who.int/news-room/fact-sheets/detail/lung-cancer"
URL_B = "https://www.who.int/news-room/fact-sheets/detail/cancer"


def _page(url, relevance="dedicated_page"):
    return {"cancer_id": "CL01", "cancer_slug": "lung-cancer",
            "cancer_name": "Lung cancer", "original_url": url,
            "canonical_url": url, "page_title": "Title", "h1": "Title",
            "publisher": "World Health Organization", "language": "en",
            "published_at": "2026-04-16", "updated_at": "",
            "retrieved_at_utc": "2026-11-01T00:00:00Z",
            "page_type": "fact_sheet", "match_locations": "h2",
            "relevance_class": relevance, "relevance_reason": "reason",
            "third_party_content_flag": "FALSE",
            "rights_review_status": "pending", "review_notes": "notes"}


def _fact(url, text, heading, category="statistics"):
    return {"cancer_id": "CL01", "cancer_slug": "lung-cancer",
            "category": category, "subcategory": None, "fact_text": text,
            "fact_type": "summary", "source_url": url,
            "source_locator": heading, "heading_path": heading,
            "source_published_at": "2026-04-16", "source_updated_at": None,
            "retrieved_at_utc": "2026-11-01T00:00:00Z", "geography": "global",
            "population": "all persons", "reference_period": "2022",
            "units": "cases", "limitations": None,
            "transformation": "paraphrased_summary",
            "verification_status": "verified_on_page",
            "rights_review_status": "pending"}


def _package():
    return {
        "pages": [_page(URL_A), _page(URL_B, "brief_mention")],
        "sections": [],
        "facts": [
            _fact(URL_A, "Approved cases: 10 cases", "H2 Key facts"),
            _fact(URL_A, "Withheld cases: 20 cases", "H2 Overview"),
            _fact(URL_B, "Deleted cases: 30 cases", "H2 Key facts"),
            _fact(URL_B, "Replaced cases: 40 cases", "H2 Overview"),
        ],
        "coverage": [],
    }


def _decisions(**over):
    base = {"reviewer": "T. Approver", "reviewed_at": "2026-11-01",
            "permissible_use": "Non-commercial research only",
            "rights_evidence_url": "https://www.who.int/about/policies",
            "notes": ""}
    decisions = {
        URL_A: dict({"canonical_url": URL_A, "decision": "APPROVE_SUMMARIES"}, **base),
        URL_B: dict({"canonical_url": URL_B, "decision": "APPROVE_SUMMARIES"}, **base),
    }
    decisions.update(over)
    return decisions


@pytest.fixture
def isolated_db(test_db_url):
    from alembic import command
    from app.database.migration_check import get_alembic_config, set_alembic_url_safe
    cfg = get_alembic_config()
    set_alembic_url_safe(cfg, test_db_url)
    command.upgrade(cfg, "head")
    engine = create_engine(test_db_url)
    session = sessionmaker(bind=engine)()
    session.add(Source(
        id="who-global", organization_name="World Health Organization",
        source_name="WHO", base_url="https://www.who.int",
        country_code="GLOBAL", source_type="international_agency",
        trust_tier="TIER_1",
        authority_type="United Nations Specialized International Public Health Agency",
        license_type="CC BY-NC-SA 3.0 IGO", license_status="REVIEW_REQUIRED",
        active=True))
    session.add(Source(
        id="nci-us", organization_name="National Cancer Institute",
        source_name="NCI", base_url="https://www.cancer.gov",
        country_code="US", source_type="government", trust_tier="TIER_1",
        authority_type="NATIONAL", license_type="PUBLIC_DOMAIN",
        license_status="APPROVED", active=True))
    session.add(Cancer(slug="lung-cancer", canonical_name="Lung cancer"))
    session.commit()
    yield session
    session.close()
    engine.dispose()


def _find(db, needle):
    for record in db.query(ContentRecord).all():
        if needle in record.content:
            return record
    return None


def _reopen(db):
    bind = db.bind
    db.close()
    return sessionmaker(bind=bind)()


def _approve(db, record):
    """Synthetic exact approval for the disposable fixture only."""
    link = [item for item in record.sources if item.source_id == "who-global"][0]
    doc = db.get(SourceDocument, link.source_document_id)
    provenance = db.query(WhoFactProvenance).filter_by(
        content_record_id=record.id).one()
    provenance.rights_review_status = "approved_noncommercial"
    db.flush()
    receipt = review_snapshot(record, link, doc, provenance)
    receipt.update(reviewer="Synthetic test fixture",
                   reviewed_at="2026-12-21T00:00:00+00:00",
                   rights_evidence_url="https://example.invalid/test-only",
                   permission_reference="Synthetic testing only",
                   decision_notes="Synthetic reviewed structured fact")
    doc.publication_record_reviews = {record.id: receipt}
    doc.publication_status = "ELIGIBLE"
    doc.rights_evidence_url = "https://example.invalid/test-only"
    doc.rights_reviewed_at = datetime(2026, 12, 21)
    doc.rights_reviewer = "Synthetic test fixture"
    doc.permissible_use = "Synthetic testing only"
    doc.redistribution_allowed = True
    doc.commercial_redistribution_allowed = False
    doc.noncommercial_redistribution_allowed = True
    doc.approved_publication_content_types = ["STRUCTURED_EXTRACTION"]
    doc.derived_summary_allowed = True
    doc.attribution_required = True
    doc.attribution_text = "Synthetic attribution"
    doc.third_party_permission_status = "NOT_APPLICABLE"
    doc.third_party_permission_notes = None
    doc.quarantine_reason = None
    db.flush()
    return doc, provenance


def _add_nci_control(db):
    from publication_support import add_public_document
    cancer = db.query(Cancer).one()
    doc = add_public_document(db, "nci-us", "https://example.invalid/nci-control")
    record = ContentRecord(canonical_cancer_id=cancer.id, category="overview",
                           content="Independent NCI control text",
                           content_type="STRUCTURED_EXTRACTION", active=True,
                           version_number=1)
    db.add(record)
    db.flush()
    db.add(ContentSource(content_record_id=record.id, source_id="nci-us",
                         source_document_id=doc.id,
                         source_url=doc.original_url))
    db.flush()
    return record


def _reconciled_db(db):
    """Import, then simulate reconciliation: approve/withhold/delete/replace."""
    run_import(db, _package(), _decisions())
    _add_nci_control(db)
    approved = _find(db, "Approved cases")
    withheld = _find(db, "Withheld cases")
    deleted = _find(db, "Deleted cases")
    replaced = _find(db, "Replaced cases")
    doc, _ = _approve(db, approved)
    db.query(WhoFactProvenance).filter_by(
        content_record_id=withheld.id).one().rights_review_status = \
        "withheld_upstream"
    # Deleted identity: no record, citation, version or provenance survives.
    db.query(ContentVersion).filter_by(content_record_id=deleted.id).delete()
    db.query(WhoFactProvenance).filter_by(content_record_id=deleted.id).delete()
    db.query(ContentSource).filter_by(content_record_id=deleted.id).delete()
    db.delete(deleted)
    # Replaced original stays inactive beside the independent replacement.
    replaced.active = False
    db.commit()
    return {"approved": approved.id, "withheld": withheld.id,
            "replaced": replaced.id, "doc": doc.id}


def _snapshot(db):
    def info(needle):
        record = _find(db, needle)
        if record is None:
            return None
        provenance = db.query(WhoFactProvenance).filter_by(
            content_record_id=record.id).one_or_none()
        return (record.active, record.version_number,
                provenance.rights_review_status if provenance else None)
    approved = _find(db, "Approved cases")
    receipt_ok = False
    doc_status = None
    if approved is not None:
        link = [i for i in approved.sources if i.source_id == "who-global"][0]
        doc = db.get(SourceDocument, link.source_document_id)
        doc_status = doc.publication_status
        provenance = db.query(WhoFactProvenance).filter_by(
            content_record_id=approved.id).one_or_none()
        receipt_ok = bool(provenance and reviewed_who_fact(
            approved, link, doc, provenance))
    cancer = db.query(Cancer).one()

    def gated(use, category):
        token = publication_use.set(use)
        try:
            records, _total = ContentRepository(db).get_records(
                cancer.id, category)
            return sorted(r.content for r in records)
        finally:
            publication_use.reset(token)

    withheld = _find(db, "Withheld cases")
    by_id = []
    if withheld is not None:
        token = publication_use.set("NONCOMMERCIAL")
        try:
            by_id = SearchRepository(db).by_ids([withheld.id])
        finally:
            publication_use.reset(token)
    noncommercial_stats = gated("NONCOMMERCIAL", "statistics")
    return {
        "approved": info("Approved cases"),
        "withheld": info("Withheld cases"),
        "deleted": info("Deleted cases"),
        "replaced": info("Replaced cases"),
        "control": info("Independent NCI control"),
        "doc_status": doc_status,
        "receipt_ok": receipt_ok,
        # Actual gated queries, not set membership alone.
        "approved_visible": any("Approved cases" in text
                                for text in noncommercial_stats),
        "withheld_visible_noncommercial": any(
            "Withheld cases" in text for text in noncommercial_stats),
        "withheld_visible_commercial": any(
            "Withheld cases" in text
            for text in gated("COMMERCIAL", "statistics")),
        "approved_visible_commercial": any(
            "Approved cases" in text
            for text in gated("COMMERCIAL", "statistics")),
        "control_visible_commercial": any(
            "Independent NCI control" in text
            for text in gated("COMMERCIAL", "overview")),
        "withheld_by_id": len(by_id),
        "records": db.query(ContentRecord).count(),
        "provenance": db.query(WhoFactProvenance).count(),
        "versions": db.query(ContentVersion).count(),
    }


def test_clean_import_and_raw_replay_still_work(isolated_db):
    manifest = run_import(isolated_db, _package(), _decisions())
    isolated_db.commit()
    assert manifest["created"] == 4
    changed = _package()
    changed["facts"][0]["fact_text"] = "Approved cases: 11 cases"
    update = run_import(isolated_db, changed, _decisions())
    isolated_db.commit()
    assert update["updated"] == 1
    assert "11 cases" in _find(isolated_db, "Approved cases").content


def test_reconciled_replay_is_refused_atomically_twice(isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    assert before["deleted"] is None
    assert before["replaced"][0] is False
    assert before["approved_visible"] is True
    assert before["receipt_ok"] is True
    db = isolated_db
    for _ in range(2):
        with pytest.raises(ValueError, match="Refusing WHO reimport"):
            run_import(db, _package(), _decisions())
        db.rollback()
        db = _reopen(db)
        assert _snapshot(db) == before
    db.close()


def test_changed_evidence_is_refused_on_reconciled_data(isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    changed = _package()
    changed["facts"][0]["fact_text"] = "Approved cases: 99 cases"
    with pytest.raises(ValueError, match="Refusing WHO reimport"):
        run_import(isolated_db, changed, _decisions())
    isolated_db.rollback()
    reopened = _reopen(isolated_db)
    try:
        assert _snapshot(reopened) == before
    finally:
        reopened.close()


def _reject_row(url):
    return {"canonical_url": url, "decision": "REJECT",
            "reviewer": "T. Approver", "reviewed_at": "2026-11-01",
            "permissible_use": "x",
            "rights_evidence_url": "https://www.who.int/about/policies",
            "notes": ""}


def test_withdrawal_only_retires_target_without_collateral(isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    # A package replay carrying the rejection still refuses honestly.
    decisions = _decisions()
    decisions[URL_A] = _reject_row(URL_A)
    with pytest.raises(ValueError, match="Refusing WHO reimport"):
        run_import(isolated_db, _package(), decisions)
    isolated_db.rollback()
    assert _snapshot(isolated_db) == before
    # The scoped operation retires only the rejected document.
    result = run_who_withdrawal(isolated_db, {URL_A: _reject_row(URL_A)})
    isolated_db.commit()
    assert result["withdrawn"] == [URL_A]
    assert result["retired"] == 2
    reopened = _reopen(isolated_db)
    try:
        snap = _snapshot(reopened)
        assert snap["approved"][0] is False
        assert snap["approved_visible"] is False
        assert snap["withheld"][0] is False
        # URL_B and the independent control are exactly as before.
        assert snap["deleted"] is None
        assert snap["replaced"] == before["replaced"]
        assert snap["control"] == before["control"]
        assert snap["provenance"] == before["provenance"]
        # Repeat withdrawal is an accurate no-op, not an error or revival.
        again = run_who_withdrawal(reopened, {URL_A: _reject_row(URL_A)})
        reopened.commit()
        assert again["retired"] == 0
        assert _snapshot(reopened)["deleted"] is None
    finally:
        reopened.close()


def test_withdrawal_ambiguous_requests_refuse_before_mutation(isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    for bad in ({URL_A: dict(_reject_row(URL_A), decision="APPROVE_SUMMARIES")},
                {URL_A: _reject_row(URL_A), URL_B: _decisions()[URL_B]},
                {}):
        with pytest.raises(ValueError, match="Refusing WHO withdrawal"):
            run_who_withdrawal(isolated_db, bad)
        isolated_db.rollback()
    assert _snapshot(isolated_db) == before


def test_withdrawal_rolls_back_with_caller_transaction(isolated_db):
    _reconciled_db(isolated_db)
    run_who_withdrawal(isolated_db, {URL_A: _reject_row(URL_A)})
    assert _find(isolated_db, "Approved cases").active is False
    isolated_db.rollback()
    reopened = _reopen(isolated_db)
    try:
        snap = _snapshot(reopened)
        assert snap["approved"][0] is True
        assert snap["approved_visible"] is True
    finally:
        reopened.close()


@pytest.mark.parametrize("marker", [
    "approved", "withheld", "replaced_inactive", "receipt", "eligible",
])
def test_each_reconciled_marker_alone_refuses_replay(isolated_db, marker):
    run_import(isolated_db, _package(), _decisions())
    approved = _find(isolated_db, "Approved cases")
    withheld = _find(isolated_db, "Withheld cases")
    replaced = _find(isolated_db, "Replaced cases")
    if marker == "approved":
        db_prov = isolated_db.query(WhoFactProvenance).filter_by(
            content_record_id=approved.id).one()
        db_prov.rights_review_status = "approved_noncommercial"
    elif marker == "withheld":
        isolated_db.query(WhoFactProvenance).filter_by(
            content_record_id=withheld.id).one().rights_review_status = \
            "withheld_upstream"
    elif marker == "replaced_inactive":
        isolated_db.query(WhoFactProvenance).filter_by(
            content_record_id=replaced.id).one().rights_review_status = \
            "replaced_inactive"
        replaced.active = False
    elif marker in ("receipt", "eligible"):
        doc, _prov = _approve(isolated_db, approved)
        if marker == "receipt":
            isolated_db.query(WhoFactProvenance).filter_by(
                content_record_id=approved.id).one().rights_review_status = \
                "pending"
            doc.publication_status = "REVIEW_REQUIRED"
        else:
            doc.publication_record_reviews = None
            isolated_db.query(WhoFactProvenance).filter_by(
                content_record_id=approved.id).one().rights_review_status = \
                "pending"
    isolated_db.commit()
    with pytest.raises(ValueError, match="Refusing WHO reimport"):
        run_import(isolated_db, _package(), _decisions())
    isolated_db.rollback()


def test_cli_withdraw_only_dry_run_and_apply(tmp_path):
    """CLI withdrawal on a disposable file database; no package files used."""
    import csv
    import json
    import subprocess
    import sys
    from pathlib import Path

    from alembic import command
    from app.database.migration_check import get_alembic_config, set_alembic_url_safe

    root = Path(__file__).resolve().parent.parent
    db_path = tmp_path / "cli.db"
    url = "sqlite:///%s" % db_path
    cfg = get_alembic_config()
    set_alembic_url_safe(cfg, url)
    command.upgrade(cfg, "head")
    engine = create_engine(url)
    session = sessionmaker(bind=engine)()
    session.add(Source(
        id="who-global", organization_name="World Health Organization",
        source_name="WHO", base_url="https://www.who.int",
        country_code="GLOBAL", source_type="international_agency",
        trust_tier="TIER_1", authority_type="UN Agency",
        license_type="CC BY-NC-SA 3.0 IGO", license_status="REVIEW_REQUIRED",
        active=True))
    session.add(Cancer(slug="lung-cancer", canonical_name="Lung cancer"))
    session.commit()
    run_import(session, _package(), _decisions())
    approved = _find(session, "Approved cases")
    _approve(session, approved)
    session.commit()
    session.close()
    engine.dispose()

    sheet = tmp_path / "decisions.csv"
    fields = ["canonical_url", "page_title", "cancers", "best_classification",
              "third_party_content_flag", "suggested_decision",
              "suggestion_reason", "decision", "reviewer", "reviewed_at",
              "permissible_use", "rights_evidence_url", "notes"]
    with open(sheet, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        for target, decision in ((URL_A, "REJECT"),
                                 (URL_B, "Approved")):
            writer.writerow({"canonical_url": target, "decision": decision,
                             "reviewer": "T. Approver",
                             "reviewed_at": "2026-11-01",
                             "permissible_use": "x",
                             "rights_evidence_url":
                                 "https://www.who.int/about/policies"})

    def run_cli(*extra):
        manifest = tmp_path / "manifest.json"
        proc = subprocess.run(
            [sys.executable, str(root / "scripts" / "import_who_package.py"),
             "--database-url", url, "--decisions", str(sheet),
             "--manifest-out", str(manifest), "--withdraw-only", *extra],
            capture_output=True, text=True, cwd=str(root))
        assert proc.returncode == 0, proc.stderr
        return json.loads(manifest.read_text(encoding="utf-8")), proc.stdout

    def active(needle):
        check = create_engine(url)
        probe = sessionmaker(bind=check)()
        try:
            record = _find(probe, needle)
            return None if record is None else record.active
        finally:
            probe.close()
            check.dispose()

    dry, dry_out = run_cli()
    assert dry["committed"] is False
    assert dry["withdrawn"] == [URL_A]
    assert URL_B in " ".join(dry["skipped"])
    assert "committed=False" in dry_out
    assert active("Approved cases") is True  # dry run rolled back
    applied, _ = run_cli("--apply")
    assert applied["committed"] is True
    assert applied["retired"] == 2
    assert active("Approved cases") is False
    assert active("Deleted cases") is True  # URL_B replayed by nobody; intact


SHEET_FIELDS = ["canonical_url", "page_title", "cancers", "best_classification",
                "third_party_content_flag", "suggested_decision",
                "suggestion_reason", "decision", "reviewer", "reviewed_at",
                "permissible_use", "rights_evidence_url", "notes"]


def _write_sheet(path, rows):
    import csv
    with open(path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=SHEET_FIELDS)
        writer.writeheader()
        for url, decision in rows:
            writer.writerow({"canonical_url": url, "decision": decision,
                             "reviewer": "T. Approver",
                             "reviewed_at": "2026-11-01",
                             "permissible_use": "x",
                             "rights_evidence_url":
                                 "https://www.who.int/about/policies"})
    return path


def test_withdrawal_sheet_conflicts_and_blanks_are_rejected(tmp_path):
    from app.ingestion.who_import import load_withdrawal_decisions
    # Identical duplicates deduplicate consistently.
    sheet = _write_sheet(tmp_path / "dup.csv",
                         [(URL_A, "REJECT"), (URL_A, "REJECT")])
    assert list(load_withdrawal_decisions(str(sheet))) == [URL_A]
    for rows in ([(URL_A, "REJECT"), (URL_A, "Approved")],
                 [(URL_A, "Approved"), (URL_A, "REJECT")]):
        sheet = _write_sheet(tmp_path / "conflict.csv", rows)
        with pytest.raises(ValueError, match="Conflicting decisions"):
            load_withdrawal_decisions(str(sheet))
    sheet = _write_sheet(tmp_path / "blank.csv",
                         [("", "REJECT"), (URL_A, "REJECT")])
    with pytest.raises(ValueError, match="blank canonical_url"):
        load_withdrawal_decisions(str(sheet))


def test_direct_withdrawal_key_row_mismatch_refuses_all(isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    mismatched = dict(_reject_row(URL_B))  # row says B, key says A
    with pytest.raises(ValueError, match="Refusing WHO withdrawal"):
        run_who_withdrawal(isolated_db,
                           {URL_A: mismatched, URL_B: _reject_row(URL_B)})
    isolated_db.rollback()
    with pytest.raises(ValueError, match="Refusing WHO withdrawal"):
        run_who_withdrawal(isolated_db,
                           {"": _reject_row(URL_B), URL_B: _reject_row(URL_B)})
    isolated_db.rollback()
    assert _snapshot(isolated_db) == before


@pytest.mark.parametrize("bad_value", [None, "", "   ", 123])
def test_direct_withdrawal_invalid_supplied_url_refuses_all(
        isolated_db, bad_value):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    row = _reject_row(URL_A)
    row["canonical_url"] = bad_value
    with pytest.raises(ValueError, match="Refusing WHO withdrawal"):
        run_who_withdrawal(isolated_db,
                           {URL_A: row, URL_B: _reject_row(URL_B)})
    # Unchanged in-session, before any rollback, sibling included.
    assert _snapshot(isolated_db) == before
    isolated_db.rollback()
    reopened = _reopen(isolated_db)
    try:
        assert _snapshot(reopened) == before
    finally:
        reopened.close()


def test_direct_withdrawal_padded_key_refused(isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    padded = " %s " % URL_A
    with pytest.raises(ValueError, match="Refusing WHO withdrawal"):
        run_who_withdrawal(isolated_db,
                           {padded: _reject_row(URL_A),
                            URL_B: _reject_row(URL_B)})
    isolated_db.rollback()
    assert _snapshot(isolated_db) == before


def test_direct_withdrawal_omitted_url_field_withdraws_only_target(
        isolated_db):
    _reconciled_db(isolated_db)
    before = _snapshot(isolated_db)
    key_only = {"decision": "REJECT", "reviewer": "T. Approver",
                "reviewed_at": "2026-11-01", "permissible_use": "x",
                "rights_evidence_url": "https://www.who.int/about/policies",
                "notes": ""}
    result = run_who_withdrawal(isolated_db, {URL_A: key_only})
    isolated_db.commit()
    assert result["withdrawn"] == [URL_A]
    reopened = _reopen(isolated_db)
    try:
        snap = _snapshot(reopened)
        assert snap["approved"][0] is False
        assert snap["deleted"] is None
        assert snap["replaced"] == before["replaced"]
        assert snap["control"] == before["control"]
    finally:
        reopened.close()


def test_cli_conflicting_sheet_fails_without_manifest(tmp_path):
    import subprocess
    import sys
    from pathlib import Path

    from alembic import command
    from app.database.migration_check import get_alembic_config, set_alembic_url_safe

    root = Path(__file__).resolve().parent.parent
    db_path = tmp_path / "cli.db"
    url = "sqlite:///%s" % db_path
    cfg = get_alembic_config()
    set_alembic_url_safe(cfg, url)
    command.upgrade(cfg, "head")
    engine = create_engine(url)
    session = sessionmaker(bind=engine)()
    session.add(Source(
        id="who-global", organization_name="World Health Organization",
        source_name="WHO", base_url="https://www.who.int",
        country_code="GLOBAL", source_type="international_agency",
        trust_tier="TIER_1", authority_type="UN Agency",
        license_type="CC BY-NC-SA 3.0 IGO", license_status="REVIEW_REQUIRED",
        active=True))
    session.add(Cancer(slug="lung-cancer", canonical_name="Lung cancer"))
    session.commit()
    run_import(session, _package(), _decisions())
    session.commit()
    session.close()
    engine.dispose()

    def active(needle):
        check = create_engine(url)
        probe = sessionmaker(bind=check)()
        try:
            record = _find(probe, needle)
            return None if record is None else record.active
        finally:
            probe.close()
            check.dispose()

    orders = [
        [(URL_A, "REJECT"), (URL_B, "REJECT"), (URL_A, "Approved")],
        [(URL_A, "Approved"), (URL_B, "REJECT"), (URL_A, "REJECT")],
    ]
    for index, rows in enumerate(orders):
        sheet = _write_sheet(tmp_path / ("sheet%d.csv" % index), rows)
        for extra in ([], ["--apply"]):
            manifest = tmp_path / ("manifest%d.json" % index)
            if manifest.exists():
                manifest.unlink()
            proc = subprocess.run(
                [sys.executable,
                 str(root / "scripts" / "import_who_package.py"),
                 "--database-url", url, "--decisions", str(sheet),
                 "--manifest-out", str(manifest), "--withdraw-only", *extra],
                capture_output=True, text=True, cwd=str(root))
            assert proc.returncode != 0
            assert "Conflicting decisions" in proc.stderr
            assert not manifest.exists()  # no success manifest
            # Every target's persisted evidence is unchanged.
            assert active("Approved cases") is True
            assert active("Deleted cases") is True

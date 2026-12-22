"""Deleted-fact exclusions: synthetic fingerprints only, no private inputs.

The five L034 deletions must stay out even on a clean database with no
reconciliation markers. Fixtures fingerprint their own synthetic facts
through the production rule and pass those digests explicitly; the
bundled production digests are exercised offline, never in fixtures.
"""
import pytest
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.ingestion.who_exclusions import fingerprint_fact
from app.ingestion.who_import import run_import
from app.ingestion.who_validate import validate_package
from app.models import Cancer, ContentRecord, Source
from test_migrations import test_db_url  # noqa: F401: disposable dialect fixture

URL = "https://www.who.int/news-room/fact-sheets/detail/lung-cancer"


def _fact(text, category="statistics", heading="H2 Key facts", url=URL):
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


def _package(facts):
    return {
        "pages": [{"cancer_id": "CL01", "cancer_slug": "lung-cancer",
                   "cancer_name": "Lung cancer", "original_url": URL,
                   "canonical_url": URL, "page_title": "T", "h1": "T",
                   "publisher": "WHO", "language": "en",
                   "published_at": "2026-04-16", "updated_at": "",
                   "retrieved_at_utc": "2026-11-01T00:00:00Z",
                   "page_type": "fact_sheet", "match_locations": "h2",
                   "relevance_class": "dedicated_page",
                   "relevance_reason": "r", "third_party_content_flag": "FALSE",
                   "rights_review_status": "pending", "review_notes": "n"}],
        "sections": [],
        "facts": facts,
        "coverage": [],
    }


def _decisions():
    return {URL: {"canonical_url": URL, "decision": "APPROVE_SUMMARIES",
                  "reviewer": "T. Approver", "reviewed_at": "2026-11-01",
                  "permissible_use": "x",
                  "rights_evidence_url": "https://www.who.int/about/policies",
                  "notes": ""}}


TARGET = _fact("Synthetic deleted burden: 10 cases", heading="H2 Key facts")
SIBLING = _fact("Legitimate sibling on the same page: 20 cases",
                heading="H2 Overview")
NEAR = _fact("Synthetic deleted burden: 11 cases", heading="H2 Burden")
DIGESTS = {fingerprint_fact(TARGET)}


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
        trust_tier="TIER_1", authority_type="UN Agency",
        license_type="CC BY-NC-SA 3.0 IGO", license_status="REVIEW_REQUIRED",
        active=True))
    session.add(Cancer(slug="lung-cancer", canonical_name="Lung cancer"))
    session.commit()
    yield session
    session.close()
    engine.dispose()


def test_fingerprint_ignores_order_and_whitespace_not_content():
    shuffled = dict(TARGET, fact_text="  Synthetic deleted   burden:\n 10 cases ")
    assert fingerprint_fact(shuffled) == fingerprint_fact(TARGET)
    assert fingerprint_fact(NEAR) not in DIGESTS
    # Same text on another page or in another category is another fact.
    assert fingerprint_fact(dict(TARGET, source_url=URL + "x")) not in DIGESTS
    assert fingerprint_fact(dict(TARGET, category="overview")) not in DIGESTS


def test_validation_blocks_excluded_fact():
    report = validate_package(_package([TARGET, SIBLING]), {},
                              exclusions=DIGESTS)
    assert any("Excluded deleted fact" in item for item in report["errors"])


def test_clean_import_refuses_twice_without_mutation(isolated_db):
    package = _package([TARGET, SIBLING])
    for _ in range(2):
        with pytest.raises(ValueError, match="excluded deleted"):
            run_import(isolated_db, package, _decisions(),
                       exclusions=DIGESTS)
        isolated_db.rollback()
    assert isolated_db.query(ContentRecord).count() == 0


def test_bundled_metadata_has_five_distinct_digests():
    from app.ingestion.who_exclusions import load_exclusions
    entries = load_exclusions()
    assert sorted(e["audit"] for e in entries) == ["16", "51", "52", "53", "54"]
    assert len({e["fingerprint"] for e in entries}) == 5
    assert all(e["cancer_slug"] and e["category"] for e in entries)


def test_stale_slug_cannot_dodge_exclusion(isolated_db):
    stale = dict(TARGET, cancer_slug="stale-slug")
    report = validate_package(_package([stale, SIBLING]), {},
                              exclusions=DIGESTS)
    assert any("subject" in item.lower() or "Excluded" in item
               for item in report["errors"])
    with pytest.raises(ValueError):
        run_import(isolated_db, _package([stale, SIBLING]), _decisions(),
                   exclusions=DIGESTS)
    isolated_db.rollback()
    assert isolated_db.query(ContentRecord).count() == 0


def test_absent_slug_resolves_from_page(isolated_db):
    absent = dict(TARGET, cancer_slug="")
    with pytest.raises(ValueError, match="excluded deleted"):
        run_import(isolated_db, _package([absent, SIBLING]), _decisions(),
                   exclusions=DIGESTS)
    isolated_db.rollback()
    assert isolated_db.query(ContentRecord).count() == 0


def test_conflicting_page_mappings_refused(isolated_db):
    package = _package([SIBLING])
    clash = dict(package["pages"][0], cancer_slug="other-cancer")
    package["pages"] = package["pages"] + [clash]
    report = validate_package(package, {}, exclusions=DIGESTS)
    assert report["errors"]
    with pytest.raises(ValueError):
        run_import(isolated_db, package, _decisions(), exclusions=DIGESTS)
    isolated_db.rollback()
    assert isolated_db.query(ContentRecord).count() == 0


def test_bundled_exclusions_survive_empty_supplement(isolated_db, monkeypatch):
    import app.ingestion.who_exclusions as exclusions_module
    bundled = [{"audit": "T", "cancer_slug": "lung-cancer",
                "category": "statistics",
                "fingerprint": next(iter(DIGESTS))}]
    monkeypatch.setattr(exclusions_module, "load_exclusions",
                        lambda: bundled)
    report = validate_package(_package([TARGET, SIBLING]), {}, exclusions=[])
    assert any("Excluded deleted fact" in item for item in report["errors"])
    with pytest.raises(ValueError, match="excluded deleted"):
        run_import(isolated_db, _package([TARGET, SIBLING]), _decisions(),
                   exclusions=[])
    isolated_db.rollback()
    assert isolated_db.query(ContentRecord).count() == 0


def test_sibling_and_near_match_still_import(isolated_db):
    package = _package([NEAR, SIBLING])
    manifest = run_import(isolated_db, package, _decisions(),
                          exclusions=DIGESTS)
    isolated_db.commit()
    assert manifest["created"] == 2
    # Reordered input cannot smuggle the target back in either.
    with pytest.raises(ValueError, match="excluded deleted"):
        run_import(isolated_db, _package([SIBLING, TARGET]), _decisions(),
                   exclusions=DIGESTS)
    isolated_db.rollback()
    assert isolated_db.query(ContentRecord).count() == 2

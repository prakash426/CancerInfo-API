"""Offline six-cancer candidate path: synthetic HTML only (H011).

No network, no database, no publication: outputs stay HELD for review.
"""
import pytest

from app.sources.candidate_discovery import (
    TARGET_SLUGS, discover_candidate_links, parse_candidate_sections,
    review_package,
)

HUB = """
<html><body><main>
<h1>Liver and Bile Duct Cancer</h1>
<nav><a href="/types/liver/what-is-liver-cancer">Nav link</a></nav>
<a href="/types/liver/what-is-liver-cancer#signs">What Is Liver Cancer?</a>
<a href="https://www.cancer.gov/types/liver/what-is-liver-cancer">Duplicate</a>
<a href="/types/liver/bile-duct-cancer">Bile Duct Cancer</a>
<a href="/types/breast">Other cancer</a>
<a href="http://www.cancer.gov/types/liver/screening">Insecure</a>
<a href="https://user:pass@www.cancer.gov/types/liver/screening">Creds</a>
<a href="https://example.org/types/liver">Off domain</a>
</main></body></html>
"""

DETAIL = """
<html><body><main>
<h1>What Is Liver Cancer?</h1>
<h2 id="overview">What is liver cancer</h2>
<p>Primary liver cancer forms in liver tissue.</p>
<h3>Signs and symptoms</h3>
<p>Pain in the abdomen may occur.</p>
<ul><li>Weight loss</li><li>Jaundice</li></ul>
<h2>Untitled miscellaneous notes</h2>
<p>Text under a heading we cannot classify.</p>
<figure><img src="x.jpg"><figcaption>Anatomy art. Credit: Terese Winslow</figcaption></figure>
<div class="related-links"><p>Related links to other pages</p></div>
<h2>Treatment for bile duct spread</h2>
<p>Cholangiocarcinoma treatment differs and metastases are not primary.</p>
</main></body></html>
"""


SEGMENTS = {"ovarian-cancer": "ovarian", "breast-cancer": "breast",
            "colorectal-cancer": "colorectal", "lung-cancer": "lung",
            "prostate-cancer": "prostate", "liver-cancer": "liver"}


def test_all_six_slugs_accepted_and_legacy_scope_rejected():
    for slug, segment in SEGMENTS.items():
        accepted, rejected = discover_candidate_links(
            "https://www.cancer.gov/types/%s" % segment, slug,
            '<a href="/types/%s/detail">Detail</a>' % segment)
        assert [item["url"] for item in accepted] == [
            "https://www.cancer.gov/types/%s/detail" % segment]
        assert rejected == []
    assert set(SEGMENTS) == set(TARGET_SLUGS)
    with pytest.raises(ValueError):
        discover_candidate_links("https://www.cancer.gov/types/pancreatic",
                                 "pancreatic-cancer", "<a href='/x'>x</a>")


def test_document_identity_fails_closed():
    with pytest.raises(ValueError, match="scoped identity"):
        parse_candidate_sections("https://example.org/types/liver/x",
                                 "liver-cancer", DETAIL)
    with pytest.raises(ValueError, match="scoped identity"):
        parse_candidate_sections(
            "https://www.cancer.gov/types/breast/x", "liver-cancer", DETAIL)
    with pytest.raises(ValueError, match="scoped identity"):
        discover_candidate_links("https://example.org/types/liver",
                                 "liver-cancer", HUB)


def test_redirect_flags_survive_dedupe_and_credentials_never_echo():
    html = ('<a href="/types/liver/what-is-liver-cancer#a">A</a>'
            '<a href="/types/liver/what-is-liver-cancer#b">B</a>'
            '<a href="https://user:pass@www.cancer.gov/types/liver/x">C</a>')
    accepted, rejected = discover_candidate_links(
        "https://www.cancer.gov/types/liver", "liver-cancer", html,
        redirect_targets={
            "/types/liver/what-is-liver-cancer#b": "https://example.org/x"})
    assert "scope-change-on-redirect" in accepted[0]["flags"]
    assert accepted[0]["fragments"] == ["a", "b"]
    assert "user:pass" not in str(rejected) + str(accepted)


def test_bile_duct_links_quarantined_not_unmarked():
    accepted, _ = discover_candidate_links(
        "https://www.cancer.gov/types/liver", "liver-cancer", HUB)
    bile = [i for i in accepted if "bile-duct" in i["url"]]
    assert bile[0]["quarantine"] == "biliary-out-of-scope"


def test_nested_boundaries_keep_parent_context_and_exclude_art():
    html = ("<main><h1>T</h1><h2>Childhood</h2><div>"
            "<h3>Diagnosis</h3><p>Example</p>"
            "<figure><figcaption>ART</figcaption></figure></div>"
            "<h2>Adult</h2><h3>Diagnosis</h3><p>Second</p></main>")
    records = parse_candidate_sections(
        "https://www.cancer.gov/types/liver/x", "liver-cancer", html)
    by_path = {r["section_path"]: r for r in records}
    assert by_path["Childhood > Diagnosis"]["text"] == "Example"
    assert by_path["Adult > Diagnosis"]["text"] == "Second"
    assert all("ART" not in r["text"] for r in records)
    assert "figure-or-caption-excluded" in \
        by_path["Childhood > Diagnosis"]["exclusion_reasons"]


def test_subtype_and_site_flags_use_term_boundaries():
    def flags_for(slug, url, heading, body):
        html = "<main><h1>T</h1><h2>%s</h2><p>%s</p></main>" % (heading, body)
        (record,) = parse_candidate_sections(url, slug, html)
        return record["flags"]
    nsclc = flags_for("lung-cancer", "https://www.cancer.gov/types/lung/x",
                      "Non-small cell lung cancer", "NSCLC care")
    assert "subtype:nsclc" in nsclc and "subtype:sclc" not in nsclc
    sclc = flags_for("lung-cancer", "https://www.cancer.gov/types/lung/x",
                     "Small cell lung cancer", "SCLC care")
    assert "subtype:sclc" in sclc and "subtype:nsclc" not in sclc
    mixed = flags_for("lung-cancer", "https://www.cancer.gov/types/lung/x",
                      "Lung types", "NSCLC and SCLC differ")
    assert "subtype:nsclc" in mixed and "subtype:sclc" in mixed
    scope = flags_for("colorectal-cancer",
                      "https://www.cancer.gov/types/colorectal/x",
                      "Screening", "Colonoscopy finds polyps")
    assert "site:colon" not in scope and "site:rectal" not in scope
    both = flags_for("colorectal-cancer",
                     "https://www.cancer.gov/types/colorectal/x",
                     "Sites", "Colon and rectal cancers differ")
    assert "site:colon" in both and "site:rectal" in both


def test_link_rules_dedupe_fragments_and_scope():
    accepted, rejected = discover_candidate_links(
        "https://www.cancer.gov/types/liver", "liver-cancer", HUB)
    urls = [item["url"] for item in accepted]
    assert urls == ["https://www.cancer.gov/types/liver/what-is-liver-cancer",
                    "https://www.cancer.gov/types/liver/bile-duct-cancer"]
    assert accepted[0]["fragments"] == ["signs"]
    assert "duplicate-link" in accepted[0]["flags"]
    reasons = {item["reason"] for item in rejected}
    assert reasons == {"off-topic-destination", "non-https",
                       "credentials-in-url", "unapproved-host"}


def test_redirect_scope_change_flagged(  ):
    accepted, _ = discover_candidate_links(
        "https://www.cancer.gov/types/liver", "liver-cancer",
        '<a href="/types/liver/old">Old</a>',
        redirect_targets={"/types/liver/old": "https://example.org/x"})
    assert "scope-change-on-redirect" in accepted[0]["flags"]


def test_sections_exclude_boilerplate_and_flag_unknown():
    records = parse_candidate_sections(
        "https://www.cancer.gov/types/liver/what-is-liver-cancer",
        "liver-cancer", DETAIL, {"updated_at": None})
    by_path = {r["section_path"]: r for r in records}
    assert by_path["What is liver cancer"]["category"] == "overview"
    assert "Weight loss" in \
        by_path["What is liver cancer > Signs and symptoms"]["text"]
    unknown = by_path["Untitled miscellaneous notes"]
    assert unknown["category"] is None
    assert unknown["review_state"] == "REVIEW"
    assert "unknown-heading" in unknown["flags"]
    bile = by_path["Treatment for bile duct spread"]
    assert "biliary-context" in bile["flags"]
    assert "metastatic-context" in bile["flags"]
    assert all("Terese Winslow" not in r["text"] for r in records)
    assert all("Related links" not in r["text"] for r in records)
    assert all(r["publication_status"] == "HELD" for r in records)
    assert all(r["source_updated_at"] is None for r in records)


def test_lung_and_colorectal_qualifiers_stay_explicit():
    html = ("<main><h1>Lung</h1><h2>Non-small cell lung cancer "
            "treatment</h2><p>NSCLC options.</p></main>")
    (record,) = parse_candidate_sections(
        "https://www.cancer.gov/types/lung/x", "lung-cancer", html)
    assert "subtype:nsclc" in record["flags"]
    html = ("<main><h1>CRC</h1><h2>Rectal cancer treatment</h2>"
            "<p>Rectal options only.</p></main>")
    (record,) = parse_candidate_sections(
        "https://www.cancer.gov/types/colorectal/x",
        "colorectal-cancer", html)
    assert "site:rectal" in record["flags"]
    assert "site:colon" not in record["flags"]


def test_replay_determinism_changed_content_and_duplicates():
    first = review_package("https://www.cancer.gov/types/liver/x",
                           "liver-cancer", DETAIL)
    replay = review_package("https://www.cancer.gov/types/liver/x",
                            "liver-cancer", DETAIL)
    assert first == replay
    prior = {r["section_path"]: r["content_hash"]
             for r in first["sections"]}
    changed_html = DETAIL.replace("Primary liver cancer forms",
                                  "Primary liver cancer begins")
    changed = review_package("https://www.cancer.gov/types/liver/x",
                             "liver-cancer", changed_html, prior_hashes=prior)
    assert any("changed-content" in r["flags"] for r in changed["sections"])
    dup_html = ("<main><h1>X</h1><h2>Symptoms</h2><p>Same text.</p>"
                "<h2>Signs and symptoms</h2><p>Same text.</p></main>")
    records = parse_candidate_sections(
        "https://www.cancer.gov/types/liver/x", "liver-cancer", dup_html)
    assert any("duplicate-section" in r["flags"] for r in records)


def test_ovarian_preservation_and_legacy_list_untouched():
    import asyncio
    from app.sources.adapters.nci import NCIAdapter
    html = ("<main><h1>Ovarian</h1><h2>Living with ovarian cancer</h2>"
            "<p>Coping support text.</p></main>")
    (record,) = parse_candidate_sections(
        "https://www.cancer.gov/types/ovarian/coping",
        "ovarian-cancer", html)
    assert record["cancer_slug"] == "ovarian-cancer"
    assert record["publication_status"] == "HELD"
    legacy = asyncio.run(NCIAdapter().discover_urls())
    assert [row["cancer_slug"] for row in legacy] == [
        "breast-cancer", "lung-cancer", "colorectal-cancer",
        "prostate-cancer", "pancreatic-cancer"]


def test_section_nav_layout_class_is_not_navigation():
    html = ('<main class="contentzone has-section-nav"><h1>T</h1>'
            "<h2>Symptoms</h2><p>Real section text.</p>"
            '<div class="related-links"><p>Related text</p></div></main>')
    (record,) = parse_candidate_sections(
        "https://www.cancer.gov/types/liver/x", "liver-cancer", html)
    assert record["text"] == "Real section text."


def test_missing_review_inputs_stay_held_without_side_effects():
    package = review_package("https://www.cancer.gov/types/liver/x",
                             "liver-cancer", DETAIL)
    assert package["publication_status"] == "HELD"
    assert "no database writes" in package["side_effects"]
    assert all(r["version_identity"].startswith("sha256:")
               for r in package["sections"])


def test_list_paragraphs_cannot_reintroduce_excluded_descendants():
    html = ("<h2>Symptoms</h2><ul><li><p>Example <em>only</em></p>"
            "<figure><figcaption>ART</figcaption></figure>"
            "<div class='related-links'>Referral</div>"
            "<ul><li>Second</li></ul></li></ul>")
    package = review_package("https://www.cancer.gov/types/liver",
                             "liver-cancer", html)
    (record,) = package["sections"]
    assert record["text"].split() == ["Example", "only", "Second"]
    assert "figure-or-caption-excluded" in record["exclusion_reasons"]
    assert record["publication_status"] == "HELD"

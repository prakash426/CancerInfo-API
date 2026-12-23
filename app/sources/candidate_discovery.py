"""Opt-in offline candidate discovery for the six target cancers (H011).

Given explicit scoped seeds and already-supplied HTML fixtures, this
module enumerates same-site candidate links and parses sections for
human review. It never fetches, never writes a database, never grants
access and never authorises use: every output is HELD for review.
Legacy adapters, lists and publication behaviour are untouched.
"""
import hashlib
import re
from urllib.parse import parse_qsl, urlencode, urljoin, urlsplit, urlunsplit

from bs4 import BeautifulSoup

from app.core.constants import CANONICAL_CATEGORIES, CATEGORY_ALIASES
from app.normalization.hash import compute_content_hash
from app.normalization.taxonomy import SECTION_HEURISTICS

SOURCE_ID = "nci-us"
APPROVED_HOST = "www.cancer.gov"
TARGET_SLUGS = (
    "ovarian-cancer", "breast-cancer", "colorectal-cancer",
    "lung-cancer", "prostate-cancer", "liver-cancer",
)
# Taxonomy slug -> NCI /types/ path segment.
SLUG_SEGMENTS = {
    "ovarian-cancer": "ovarian", "breast-cancer": "breast",
    "colorectal-cancer": "colorectal", "lung-cancer": "lung",
    "prostate-cancer": "prostate", "liver-cancer": "liver",
}
HELD = "HELD"
REVIEW = "REVIEW"

_EXCLUDED_CONTAINERS = ("nav", "footer", "header", "aside", "form")
_THIRD_PARTY_SIGNALS = ("terese winslow", "illustration by", "photo by",
                        "credit:", "courtesy of", "reprinted", "©")


def _safe_netloc(parts):
    """Host evidence without ever echoing credentials."""
    host = (parts.hostname or "").lower()
    try:
        port = parts.port
    except ValueError:
        port = None
    return "%s:%d" % (host, port) if port else host


def _normalise_url(raw, parent_url):
    """Resolve and normalise a link; fragments stay as evidence."""
    absolute = urljoin(parent_url, raw or "")
    parts = urlsplit(absolute)
    query = urlencode([(k, v) for k, v in parse_qsl(parts.query)
                       if not k.lower().startswith("utm_")])
    normalised = urlunsplit((parts.scheme.lower(), _safe_netloc(parts),
                             parts.path, query, ""))
    return normalised, parts.fragment


def _validate_identity(url, cancer_slug, role):
    """Fail closed unless a URL is the scoped HTTPS identity expected."""
    if cancer_slug not in TARGET_SLUGS:
        raise ValueError("cancer %r is outside the six target slugs"
                         % cancer_slug)
    parts = urlsplit(url or "")
    reason = _link_rejection(parts, cancer_slug)
    if reason:
        raise ValueError("%s URL fails scoped identity (%s): %s"
                         % (role, reason, _safe_netloc(parts)
                            or "no-host"))


def _link_rejection(parts, cancer_slug):
    """Reason a candidate link is out of scope, or None when accepted."""
    if parts.scheme != "https":
        return "non-https"
    if parts.username or parts.password:
        return "credentials-in-url"
    if (parts.hostname or "").lower() != APPROVED_HOST:
        return "unapproved-host"
    segment = SLUG_SEGMENTS[cancer_slug]
    path = parts.path.lower()
    if not (path == "/types/%s" % segment
            or path.startswith("/types/%s/" % segment)):
        return "off-topic-destination"
    return None


def discover_candidate_links(parent_url, cancer_slug, html,
                             redirect_targets=None):
    """Enumerate proposed same-site links from supplied HTML only.

    Returns (accepted, rejected): accepted links keep parent, original
    href, normalised URL, cancer and heading text; fragments are kept
    as evidence. Duplicates collapse on the normalised URL without a
    fragment. Redirect targets supplied by the caller are flagged, but
    nothing is fetched.
    """
    _validate_identity(parent_url, cancer_slug, "parent")
    soup = BeautifulSoup(html or "", "html.parser")
    accepted, rejected, seen = [], [], {}
    for anchor in soup.find_all("a", href=True):
        raw = anchor.get("href")
        normalised, fragment = _normalise_url(raw, parent_url)
        # Rejection judges the original target, credentials included;
        # only the emitted evidence is sanitised.
        parts = urlsplit(urljoin(parent_url, raw or ""))
        heading = anchor.get_text(" ", strip=True) or None
        reason = _link_rejection(parts, cancer_slug)
        if reason:
            raw_parts = urlsplit(urljoin(parent_url, raw or ""))
            safe_href = normalised if (raw_parts.username
                                       or raw_parts.password) else raw
            rejected.append({"original_href": safe_href,
                             "url": normalised, "reason": reason})
            continue
        entry = {"parent_url": parent_url, "original_href": raw,
                 "url": normalised, "cancer_slug": cancer_slug,
                 "heading": heading, "fragments": [],
                 "flags": [], "quarantine": None}
        if cancer_slug == "liver-cancer" \
                and "bile-duct" in parts.path.lower():
            entry["quarantine"] = "biliary-out-of-scope"
            entry["flags"].append("quarantined:biliary-out-of-scope")
        if redirect_targets and raw in redirect_targets:
            target = urljoin(parent_url, redirect_targets[raw])
            target_parts = urlsplit(target)
            entry["flags"].append(
                "redirect:%s" % urlunsplit(
                    (target_parts.scheme.lower(),
                     _safe_netloc(target_parts), target_parts.path,
                     "", "")))
            if _link_rejection(target_parts, cancer_slug):
                entry["flags"].append("scope-change-on-redirect")
        if fragment:
            entry["fragments"].append(fragment)
        if normalised in seen:
            # Retain every concerning flag and fragment from duplicates.
            seen[normalised]["flags"] = sorted(set(
                seen[normalised]["flags"] + entry["flags"]
                + ["duplicate-link"]))
            seen[normalised]["fragments"].extend(entry["fragments"])
            if entry["quarantine"] and not seen[normalised]["quarantine"]:
                seen[normalised]["quarantine"] = entry["quarantine"]
            continue
        seen[normalised] = entry
        accepted.append(entry)
    return accepted, rejected


def _category_for_heading(heading):
    """Canonical category for a heading, or None (never overview)."""
    raw_lower = (heading or "").strip().lower()
    slugified = raw_lower.replace(" ", "_").replace("-", "_")
    if slugified in CANONICAL_CATEGORIES:
        return slugified
    if raw_lower in CATEGORY_ALIASES:
        return CATEGORY_ALIASES[raw_lower]
    for pattern, canonical in SECTION_HEURISTICS:
        if re.search(pattern, raw_lower):
            return canonical
    return None


def _context_flags(slug, heading, text):
    """Scope qualifiers that must stay explicit for reviewers."""
    blob = "%s %s" % (heading or "", text or "")
    lower = blob.lower()
    flags = []
    if slug == "liver-cancer":
        if "bile duct" in lower or "cholangiocarcinoma" in lower:
            flags.append("biliary-context")
        if "child" in lower or "pediatric" in lower \
                or "hepatoblastoma" in lower:
            flags.append("pediatric-context")
        if "metasta" in lower:
            flags.append("metastatic-context")
    if slug == "lung-cancer":
        if re.search(r"\bnsclc\b", lower) or "non-small cell" in lower:
            flags.append("subtype:nsclc")
        # "small cell" inside "non-small cell" is not an SCLC signal.
        if re.search(r"\bsclc\b", lower) \
                or re.search(r"(?<!non-)small cell", lower):
            flags.append("subtype:sclc")
    if slug == "colorectal-cancer":
        if re.search(r"\bcolon\b", lower):
            flags.append("site:colon")
        if re.search(r"\brectal\b|\brectum\b", lower):
            flags.append("site:rectal")
    for term in ("in women", "in men", "children", "adults", "pregnan"):
        if term in lower:
            flags.append("population:%s" % term)
    return flags


def _is_boilerplate(node):
    classes = " ".join(node.get("class") or []).lower()
    node_id = (node.get("id") or "").lower()
    text = node.get_text(" ", strip=True).lower()
    return ("related" in classes or "nav" in classes or "footer" in classes
            or "related" in node_id or text.startswith("related links")
            or text.startswith("on this page"))


def parse_candidate_sections(url, cancer_slug, html, metadata=None):
    """Parse supplied HTML into deterministic HELD review records.

    Nested h2/h3 boundaries, lists and qualifiers are preserved in the
    section path and text. Navigation, related links, figures, captions
    and credits never become facts; third-party signals are flagged.
    Unknown headings enter REVIEW with no category instead of falling
    back to overview. No record here is publishable.
    """
    _validate_identity(url, cancer_slug, "document")
    meta = metadata or {}
    soup = BeautifulSoup(html or "", "html.parser")
    title_node = soup.find("h1")
    title = title_node.get_text(" ", strip=True) if title_node else None
    main = soup.find("article") or soup.find("main") or soup.body or soup

    def excluded(node):
        """True when a node sits in navigation, related or credit blocks."""
        for parent in [node] + list(node.parents):
            if parent.name in _EXCLUDED_CONTAINERS:
                return True
            if parent.name in ("figure", "figcaption"):
                return True
            # Whole class tokens only: layout classes such as
            # "has-section-nav" on <main> are not navigation blocks.
            tokens = [token.lower()
                      for token in (parent.get("class") or [])]
            node_id = (parent.get("id") or "").lower()
            if any(token in ("nav", "navigation", "related")
                   or token.startswith("related-") for token in tokens) \
                    or "related" in node_id:
                return True
        return False

    # Single document-order traversal: nested containers are visited
    # once, parent headings stay in the section path, and every block
    # belongs to exactly one section.
    drafts, current, parents = [], None, []
    for node in main.find_all(["h2", "h3", "p", "li", "figure"]):
        if node.name in ("h2", "h3"):
            if excluded(node) or _is_boilerplate(node):
                current = None
                continue
            heading_text = node.get_text(" ", strip=True)
            level = int(node.name[1])
            if level == 2:
                parents = [heading_text]
            else:
                parents = (parents[:1] + [heading_text]) if parents \
                    else [heading_text]
            current = {"heading": heading_text, "level": level,
                       "path": " > ".join(parents),
                       "locator": node.get("id") or heading_text,
                       "parts": [], "exclusions": [], "third_party": []}
            drafts.append(current)
            continue
        if current is None:
            continue
        if node.name == "figure" or excluded(node):
            if any(signal in node.get_text(" ", strip=True).lower()
                   for signal in _THIRD_PARTY_SIGNALS) \
                    or node.name == "figure":
                current["exclusions"].append("figure-or-caption-excluded")
            continue
        # Each text node belongs only to its nearest paragraph/list item.
        # Reading the whole parent would also pull in nested captions.
        text = " ".join(
            value.strip() for value in node.strings
            if value.strip() and value.find_parent(["p", "li"]) is node
            and not excluded(value.parent)
        )
        if not text:
            continue
        if any(signal in text.lower() for signal in _THIRD_PARTY_SIGNALS):
            current["third_party"].append("third-party-signal")
            current["exclusions"].append("credited-material-excluded")
            continue
        current["parts"].append(text)

    records, seen_text = [], {}
    for draft in drafts:
        body = "\n\n".join(draft["parts"]).strip()
        if not body:
            continue
        category = _category_for_heading(draft["heading"])
        flags = _context_flags(cancer_slug, draft["path"], body)
        digest = compute_content_hash(body)
        record = {
            "source_id": SOURCE_ID,
            "url": url,
            "title": title,
            "cancer_slug": cancer_slug,
            "jurisdiction": "US",
            "category": category,
            "audience": meta.get("audience", "patient"),
            "section_path": draft["path"],
            "heading_level": draft["level"],
            "source_locator": draft["locator"],
            "source_published_at": meta.get("published_at"),
            "source_updated_at": meta.get("updated_at"),
            "content_hash": digest,
            "version_identity": "sha256:%s" % digest,
            "exclusion_reasons": sorted(set(draft["exclusions"])),
            "flags": sorted(set(flags + draft["third_party"])),
            "review_state": REVIEW if category is None else HELD,
            "publication_status": HELD,
            "text": body,
        }
        key = (category, digest)
        if key in seen_text:
            record["flags"] = sorted(set(record["flags"]
                                         + ["duplicate-section"]))
            record["duplicate_of"] = seen_text[key]
        else:
            seen_text[key] = draft["path"]
        if category is None:
            record["flags"] = sorted(set(record["flags"]
                                         + ["unknown-heading"]))
            record["review_state"] = REVIEW
        records.append(record)
    return records


def review_package(url, cancer_slug, html, metadata=None,
                   prior_hashes=None):
    """Deterministic offline review output for one supplied document.

    `prior_hashes` maps section path -> previously seen content hash;
    a changed hash is flagged as changed content, an identical replay
    reproduces the same records with no side effects.
    """
    records = parse_candidate_sections(url, cancer_slug, html, metadata)
    prior = prior_hashes or {}
    for record in records:
        previous = prior.get(record["section_path"])
        if previous is not None and previous != record["content_hash"]:
            record["flags"] = sorted(set(record["flags"]
                                         + ["changed-content"]))
    document_hash = compute_content_hash(html or "")
    return {
        "source_id": SOURCE_ID,
        "url": url,
        "cancer_slug": cancer_slug,
        "document_hash": document_hash,
        "version_identity": "sha256:%s" % document_hash,
        "sections": records,
        "publication_status": HELD,
        "side_effects": "none: offline review only; no database writes, "
                        "no publication, no access grants, no "
                        "authorisation for any use",
    }

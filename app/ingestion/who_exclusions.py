"""Fingerprints of WHO facts deleted by human decision (L034 audits).

A deletion leaves no database row to guard, so the exclusion lives in
version control as digests. The fingerprint binds subject (cancer
slug), source (canonical URL), category and the exact fact text after
one deterministic normalisation: Unicode NFKC, then every whitespace
run collapsed to a single space with ends stripped. Nothing else is
normalised, so a changed word or number is a different fact, while
reordering or rewrapping the input changes nothing. List position,
database IDs, whole pages and text patterns are never keys. Only the
minimal metadata in who_exclusions.json is stored; fact text is not.

Subject identity is resolved from the page mapping the importer uses
to store the fact (cancer_id + canonical URL -> page cancer_slug),
never from the fact row alone: a stale fact slug cannot change the
digest, an omitted slug resolves from its page, and conflicting page
mappings or mismatched slugs are inconsistencies, not identities.
Bundled exclusions are mandatory: caller-supplied entries are strictly
additive and can never replace or empty the bundled set.
"""
import hashlib
import json
import unicodedata
from pathlib import Path

_FILE = Path(__file__).with_name("who_exclusions.json")


def _normalise(text):
    return " ".join(unicodedata.normalize("NFKC", text or "").split())


def fingerprint_fact(fact, subject=None):
    """Deterministic SHA-256 identity for one package fact."""
    slug = subject if subject is not None else fact.get("cancer_slug")
    payload = "\x1f".join([
        (slug or "").strip(),
        (fact.get("source_url") or "").strip(),
        (fact.get("category") or "").strip(),
        _normalise(fact.get("fact_text")),
    ])
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def load_exclusions():
    """Bundled exclusion entries: audit label, slug, category, digest."""
    with open(_FILE, encoding="utf-8") as handle:
        return json.load(handle)


def _page_subjects(pkg):
    """(cancer_id, canonical URL) -> slug, plus conflicting keys."""
    subjects, conflicts = {}, set()
    for row in pkg.get("pages", []):
        key = (row.get("cancer_id"), row.get("canonical_url")
               or row.get("original_url"))
        slug = (row.get("cancer_slug") or "").strip()
        if key in subjects and subjects[key] != slug:
            conflicts.add(key)
        subjects.setdefault(key, slug)
    return subjects, conflicts


def subject_errors(pkg):
    """Subject-identity inconsistencies in a package (never raises)."""
    subjects, conflicts = _page_subjects(pkg)
    errors = []
    for cid, url in sorted(conflicts, key=str):
        errors.append(
            "Inconsistent WHO subject identity: conflicting page slugs "
            "for %s %s; resolve the page mapping." % (cid, url))
    for fact in pkg.get("facts", []):
        if not fact.get("source_url"):
            continue
        key = (fact.get("cancer_id"), fact.get("source_url"))
        if key in conflicts:
            continue  # already reported at mapping level
        resolved = subjects.get(key)
        if resolved is None:
            errors.append(
                "Inconsistent WHO subject identity: no page mapping "
                "for %s %s; the subject cannot be resolved."
                % (key[0], key[1]))
            continue
        supplied = (fact.get("cancer_slug") or "").strip()
        if supplied and supplied != resolved:
            errors.append(
                "Inconsistent WHO subject identity: fact slug %r does "
                "not match page slug %r for %s %s."
                % (supplied, resolved, key[0], key[1]))
    return errors


def _resolved_subject(pkg, fact, subjects):
    key = (fact.get("cancer_id"), fact.get("source_url"))
    return subjects.get(key)


def find_excluded_facts(pkg, exclusions=None):
    """Package facts whose fingerprint is excluded (order independent).

    Bundled entries always apply; `exclusions` only adds digests.
    Facts whose subject cannot be resolved are skipped here and are
    reported through subject_errors instead.
    """
    bundled = load_exclusions()
    entries = list(bundled)
    if exclusions:
        entries.extend(exclusions)
    digests, by_digest = set(), {}
    for entry in entries:
        if isinstance(entry, dict):
            digests.add(entry["fingerprint"])
            by_digest.setdefault(entry["fingerprint"], entry)
        else:
            digests.add(entry)
    subjects, conflicts = _page_subjects(pkg)
    found = []
    for fact in pkg.get("facts", []):
        if not fact.get("source_url"):
            continue
        key = (fact.get("cancer_id"), fact.get("source_url"))
        if key in conflicts:
            continue
        subject = _resolved_subject(pkg, fact, subjects)
        if subject is None:
            continue
        digest = fingerprint_fact(fact, subject=subject)
        if digest in digests:
            found.append(by_digest.get(
                digest, {"fingerprint": digest, "audit": "?"}))
    return found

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
"""
import hashlib
import json
import unicodedata
from pathlib import Path

_FILE = Path(__file__).with_name("who_exclusions.json")


def _normalise(text):
    return " ".join(unicodedata.normalize("NFKC", text or "").split())


def fingerprint_fact(fact):
    """Deterministic SHA-256 identity for one package fact."""
    payload = "\x1f".join([
        (fact.get("cancer_slug") or "").strip(),
        (fact.get("source_url") or "").strip(),
        (fact.get("category") or "").strip(),
        _normalise(fact.get("fact_text")),
    ])
    return hashlib.sha256(payload.encode("utf-8")).hexdigest()


def load_exclusions():
    """Bundled exclusion entries: audit label, slug, category, digest."""
    with open(_FILE, encoding="utf-8") as handle:
        return json.load(handle)


def find_excluded_facts(pkg, exclusions=None):
    """Package facts whose fingerprint is excluded (order independent)."""
    entries = load_exclusions() if exclusions is None else exclusions
    digests = {entry["fingerprint"] if isinstance(entry, dict) else entry
               for entry in entries}
    by_digest = {entry["fingerprint"]: entry for entry in
                 (load_exclusions() if exclusions is None else entries)
                 if isinstance(entry, dict)}
    found = []
    for fact in pkg.get("facts", []):
        digest = fingerprint_fact(fact)
        if digest in digests:
            found.append(by_digest.get(
                digest, {"fingerprint": digest, "audit": "?"}))
    return found

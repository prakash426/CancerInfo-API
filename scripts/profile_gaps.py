"""Run python -m scripts.profile_gaps MATRIX.csv. Read-only planning, never clearance."""
import argparse
import csv
import json
import re
from collections import Counter, defaultdict

from app.core.constants import CANONICAL_CATEGORIES

TARGETS = ("ovarian", "breast", "colorectal", "lung", "prostate", "liver")
CORE = ("overview", "symptoms|signs", "risk_factors", "diagnosis", "staging",
        "treatment", "supportive_care", "side_effects")
CONDITIONAL = ("screening", "prevention", "prognosis|survival", "follow_up")
SNAPSHOT = "cancer,category,country,source,commercial_observed,noncommercial_projected"
EXPORT = "scope,cancer,category,country,citing_sources,published_records"
SCOPES = ("COMMERCIAL", "NONCOMMERCIAL")


def read_counts(stream):
    rows = csv.reader(stream, strict=True)
    header = next(rows, [])
    if header == SNAPSHOT.split(","):
        labels = ("commercial_observed", "noncommercial_projected")
    elif header == EXPORT.split(","):
        labels = ("commercial_export", "noncommercial_export")
    else:
        raise ValueError("Unknown matrix header")
    counts = {label: defaultdict(Counter) for label in labels}
    seen = set()
    for i, row in enumerate(rows, 2):
        if len(row) != 6:
            raise ValueError(f"Wrong column count at row {i}")
        if labels[0] == "commercial_observed":
            slug, category, country, sources, default, projected = row
            values = zip(labels, (default, projected))
        else:
            scope, slug, category, country, sources, value = row
            if scope not in SCOPES:
                raise ValueError(f"Invalid scope at row {i}")
            values = [(labels[SCOPES.index(scope)], value)]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or category not in CANONICAL_CATEGORIES:
            raise ValueError(f"Invalid identity at row {i}")
        source_ids = sources.split("|") if sources else []
        if (country != country.strip() or len(set(source_ids)) != len(source_ids)
                or any(not s or s.strip() != s for s in source_ids)):
            raise ValueError(f"Invalid group at row {i}")
        for label, raw in values:
            key = (label, slug, category, country, tuple(sorted(source_ids)))
            if key in seen:
                raise ValueError(f"Duplicate group at row {i}")
            seen.add(key)
            if not re.fullmatch(r"[0-9]+", raw) or (int(raw) and not sources):
                raise ValueError(f"Invalid count or missing citation source at row {i}")
            counts[label][slug][category] += int(raw)
    expected = set(counts[labels[0]]) | {name + "-cancer" for name in TARGETS}
    for label, cancers in counts.items():
        if set(cancers) != expected:
            raise ValueError(f"Missing target or inconsistent cancer sets in {label}")
        for slug, cells in cancers.items():
            if set(cells) != set(CANONICAL_CATEGORIES):
                raise ValueError(f"Incomplete matrix for {slug} in {label}")
    return counts


def gaps(cells, topics):
    return [topic for topic in topics if not any(cells[k] for k in topic.split("|"))]


def report(stream):
    result = {}
    for label, cancers in read_counts(stream).items():
        profiles = {}
        for name in TARGETS:
            slug = name + "-cancer"
            cells = cancers[slug]
            profiles[slug] = {
                "records": sum(cells.values()),
                "populated_categories": sum(n > 0 for n in cells.values()),
                "core_absent": gaps(cells, CORE),
                "conditional_absent_review_required": gaps(cells, CONDITIONAL),
                "candidate_only": "https://www.cancer.gov/types/" + name,
            }
        result[label] = {
            "target_records": sum(p["records"] for p in profiles.values()),
            "core_absent_count": sum(len(p["core_absent"]) for p in profiles.values()),
            "conditional_absent_count": sum(len(p["conditional_absent_review_required"])
                                            for p in profiles.values()),
            "profiles": profiles,
        }
    return {"limits": "Counts only. Verify identity, clinical relevance, rights, dates and "
            "citations separately. No automatic approval or applicability decisions.",
            "scopes": result}


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("matrix")
    with open(parser.parse_args().matrix, encoding="utf-8-sig", newline="") as handle:
        print(json.dumps(report(handle), indent=2))

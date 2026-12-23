"""Export record counts by cancer, category, jurisdiction and citing sources."""
import argparse
import csv
import sqlite3
import sys
from collections import Counter, defaultdict
from pathlib import Path

from sqlalchemy import create_engine
from sqlalchemy.orm import Session, joinedload

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.core.constants import CANONICAL_CATEGORIES
from app.core.publication_access import publication_use
from app.models import Cancer, ContentRecord
from app.repositories.publication import PublicEvidence


def coverage_rows(db, scope):
    token = publication_use.set(scope)
    try:
        eligible = PublicEvidence(db)
        counts = defaultdict(Counter)
        records = db.query(ContentRecord).options(joinedload(ContentRecord.sources)).filter(eligible.records())
        for record in records:
            if record.category not in CANONICAL_CATEGORIES:
                raise ValueError(f"Published record {record.id} has an unknown category")
            key = (record.canonical_cancer_id, record.category)
            sources = tuple(sorted({link.source_id for link in record.sources}))
            counts[key][(record.country_code or "", sources)] += 1

        rows = []
        for cancer in db.query(Cancer).order_by(Cancer.slug):
            for category in CANONICAL_CATEGORIES:
                groups = counts.get((cancer.id, category))
                if not groups:
                    rows.append((scope, cancer.slug, category, "", "", 0))
                    continue
                for (country, sources), count in sorted(groups.items()):
                    rows.append((scope, cancer.slug, category, country, "|".join(sources), count))
        return rows
    finally:
        publication_use.reset(token)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("snapshot", type=Path, help="Path to a frozen SQLite database copy")
    args = parser.parse_args()
    uri = args.snapshot.resolve(strict=True).as_uri() + "?mode=ro"
    engine = create_engine("sqlite://", creator=lambda: sqlite3.connect(uri, uri=True))
    try:
        with Session(engine) as db:
            db.connection().exec_driver_sql("BEGIN")
            writer = csv.writer(sys.stdout, lineterminator="\n")
            writer.writerow(("scope", "cancer", "category", "country", "citing_sources", "published_records"))
            for scope in ("COMMERCIAL", "NONCOMMERCIAL"):
                writer.writerows(coverage_rows(db, scope))
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()

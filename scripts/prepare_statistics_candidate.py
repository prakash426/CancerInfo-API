"""Build the approved statistics candidate in a new local SQLite file."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import shutil
import sqlite3
import sys
import tempfile

from sqlalchemy import create_engine
from sqlalchemy.orm import Session

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from app.ingestion.history import append_version
from app.models import ContentRecord

BASE_SHA = "dcb36cde3c09ab62637a3a49bed0a1c3aa82f476641c253ed4d4d21982dab06d"
OBSERVATIONS_SHA = "1d56fd36052bd3c5e60ffe838dbc253035e81dafc056d0900e8cef62824e4161"
MATCHES_SHA = "6c46bf9f426c27bd76bcd21b56e1bd7e55c346d0768121d0ddfe898aac54214b"
METHOD = "statistics-context-20261210"


def check_file(path, expected):
    if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
        raise ValueError(f"Unexpected fingerprint for {path.name}")


def context_note(source, observation):
    if source == "aihw-au":
        return f"Standard population: {observation['standard_population']}."
    if source == "statcan-ca":
        trend = json.loads(observation["raw_fields"])["trend"]
        return (f"Trend series: {trend}. Reporting period: {observation['period_start']}–"
                f"{observation['period_end']}. Source confidence interval: "
                f"{observation['ci_low']} to {observation['ci_high']} percent per year.")
    if source == "eurostat-eu":
        meanings = {"TOT_IN": "all deaths reported in the country of occurrence",
                    "TOT_RESID": "deaths of residents"}
        basis = observation["residence_basis"]
        return f"Counting basis: {meanings[basis]} ({basis})."
    raise ValueError(f"Unexpected source {source}")


def apply_matches(session, reference, matches):
    for record_id, match in matches.items():
        record = session.get(ContentRecord, record_id)
        if (record is None or not record.active or record.category != "statistics"
                or record.cancer.slug != "ovarian-cancer" or len(record.sources) != 1
                or hashlib.sha256(record.content.encode()).hexdigest() != match["original_sha256"]):
            raise ValueError(f"Unexpected original record {record_id}")
        link = record.sources[0]
        locator = {"reference_sha256": OBSERVATIONS_SHA, "observation_ids": match["observations"]}
        observations = []
        for observation_id in match["observations"]:
            row = reference.execute(
                "SELECT o.* FROM reviewed_observations o JOIN reviewed_observation_cancers c "
                "ON c.observation_id=o.id WHERE o.id=? AND c.cancer_slug='ovarian-cancer'",
                (observation_id,),
            ).fetchone()
            if row is None or row["source_url"] != link.source_url:
                raise ValueError(f"Source observation mismatch for {record_id}")
            observations.append(row)
        if len(observations) == 1:
            row = observations[0]
            note = context_note(link.source_id, row)
            original, separator, release = record.content.partition(" Release: ")
            if not separator:
                raise ValueError(f"Missing source release for {record_id}")
            record.content = original + " " + note + separator + release
            locator.update({k: row[k] for k in ("sheet", "row_locator", "column_locator", "series_locator")})
        elif len(observations) == 2 and link.source_id == "statcan-ca":
            record.active = False
            locator["disposition"] = "Withheld pending unique source-vector mapping"
        else:
            raise ValueError(f"Unexpected match count for {record_id}")
        append_version(session, record, link, link.source_document, change_type="MANUALLY_CORRECTED",
                       parser_version=METHOD, source_locator=locator)


def build(base, observations, matches, output):
    check_file(observations, OBSERVATIONS_SHA)
    check_file(matches, MATCHES_SHA)
    # The approved snapshot is a standalone file. Refuse a live WAL/journal source.
    if any(Path(str(base) + suffix).exists() for suffix in ("-wal", "-journal")):
        raise ValueError("Use the standalone frozen baseline")
    with tempfile.TemporaryDirectory(dir=output.parent) as temp_dir:
        copy = Path(temp_dir) / "candidate.db"
        shutil.copyfile(base, copy)
        copy.chmod(0o600)
        check_file(copy, BASE_SHA)
        engine = create_engine("sqlite://", creator=lambda: sqlite3.connect(copy))
        try:
            with sqlite3.connect(observations.resolve().as_uri() + "?mode=ro", uri=True) as ref:
                ref.row_factory = sqlite3.Row
                with Session(engine) as session, session.begin():
                    apply_matches(session, ref, json.loads(matches.read_text()))
        finally:
            engine.dispose()
        os.link(copy, output)  # Atomically expose the completed copy. Refuse any existing target.


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    for name in ("base", "observations", "matches", "output"):
        parser.add_argument(name, type=Path)
    args = parser.parse_args()
    build(args.base, args.observations, args.matches, args.output)

"""Rehearse approved NCI imports on an explicitly named separate SQLite candidate."""
import argparse
import json
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from sqlalchemy import create_engine
from sqlalchemy.orm import Session
from app.ingestion.reviewed_nci import import_candidates


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--manifest", type=Path, required=True)
    parser.add_argument("--evidence-root", type=Path, required=True)
    parser.add_argument("--candidate-db", type=Path, required=True)
    parser.add_argument("--apply", action="store_true")
    args = parser.parse_args()
    target = args.candidate_db.resolve()
    frozen = Path(__file__).resolve().parents[1] / "cancerinfo.db"
    if not target.is_file() or target == frozen or (frozen.exists() and target.samefile(frozen)):
        parser.error("An existing separate candidate copy is required; frozen corpus is forbidden")
    engine = create_engine("sqlite:///" + str(target))
    try:
        with Session(engine) as db:
            result = import_candidates(db, json.loads(args.manifest.read_text()), args.evidence_root)
            if args.apply:
                db.commit()
            else:
                db.rollback()
            print(json.dumps(dict(result, applied=args.apply)))
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()

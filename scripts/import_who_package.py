"""CLI: import the WHO handoff package into a target database.

Default is a dry run that rolls back. Pass --apply to commit.
With --withdraw-only, only explicit REJECT decisions are retired through
the scoped withdrawal operation; no package is replayed.
"""
import argparse
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from app.ingestion.who_import import (load_decisions, load_withdrawal_decisions,
                                      run_import, run_who_withdrawal)
from app.ingestion.who_validate import load_package

STAGING_URL = "sqlite:////tmp/cancerinfo_staging.db"


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--database-url", default=STAGING_URL)
    parser.add_argument("--package-dir", default=".")
    parser.add_argument("--decisions", default="who_rights_decisions.csv")
    parser.add_argument("--manifest-out", default="who_load_manifest.json")
    parser.add_argument("--apply", action="store_true")
    parser.add_argument("--withdraw-only", action="store_true",
                        help="Retire only explicit REJECT decisions via "
                             "the scoped withdrawal operation; the package "
                             "is not loaded or replayed.")
    args = parser.parse_args()

    # Withdrawal refuses collapsed or blank sheet targets; ordinary
    # imports keep the established last-row-wins sheet behaviour.
    decisions = (load_withdrawal_decisions(args.decisions)
                 if args.withdraw_only else load_decisions(args.decisions))
    engine = create_engine(args.database_url)
    session = sessionmaker(bind=engine)()
    try:
        if args.withdraw_only:
            targets = {url: row for url, row in decisions.items()
                       if row.get("decision") == "REJECT"}
            skipped = ["%s (not an explicit REJECT)" % url
                       for url in sorted(decisions) if url not in targets]
            manifest = run_who_withdrawal(session, targets)
            manifest["skipped"] = list(manifest["skipped"]) + skipped
            manifest["withdrawn"] = list(manifest["withdrawn"])
        else:
            pkg = load_package(args.package_dir)
            manifest = run_import(session, pkg, decisions)
        if args.apply:
            session.commit()
            manifest["committed"] = True
        else:
            session.rollback()
            manifest["committed"] = False
    except Exception:
        session.rollback()
        raise
    finally:
        session.close()
    with open(args.manifest_out, "w", encoding="utf-8") as handle:
        json.dump(manifest, handle, indent=2)
    if args.withdraw_only:
        print("withdrawn=%s documents=%d retired=%d skipped=%d committed=%s" % (
            ",".join(manifest["withdrawn"]) or "-", manifest["documents"],
            manifest["retired"], len(manifest["skipped"]),
            manifest["committed"]))
    else:
        print("documents=%d created=%d updated=%d retired=%d provenance=%d "
              "metadata_docs=%d skipped=%d warnings=%d committed=%s" % (
                  manifest["documents"], manifest["created"], manifest["updated"],
                  manifest["retired"], manifest["provenance_rows"],
                  manifest["metadata_docs"], len(manifest["skipped"]),
                  len(manifest["warnings"]), manifest["committed"]))
        for item in manifest["warnings"][:10]:
            print("WARNING: " + item)


if __name__ == "__main__":
    main()

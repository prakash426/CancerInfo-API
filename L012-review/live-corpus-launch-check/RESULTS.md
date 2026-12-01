# Existing-corpus launch check, 23 November 2026

## Current scope

Use only the existing committed local SQL and Neon/live corpus. New passages, D1's approved-but-not-live versions and the four isolated-candidate NCI records are deferred to a later version. Prior approvals remain preserved; no activation follows. The 24 new-data minimum gaps are no longer a gate for this release. Existing coverage must be disclosed accurately; no claim of 25 complete profiles is made.

The eight G4/G5/liver passages and original reports were moved to L012-review/archive/2026-11-23-G4-G5-liver-results/. All 22 original files passed before/after SHA-256 checks; eight are passage files. ARCHIVE-MANIFEST.json records the preserved files. The prior folder contains an archive pointer only. ACTIVE-LAUNCH-SCOPE.md suspends old new-data hand-offs and imports.

## Verified now

The frozen local database hash remains dcb36cde3c09ab62637a3a49bed0a1c3aa82f476641c253ed4d4d21982dab06d. SQLite integrity passes; no FK violations. Inventory: 25 cancers, 11 sources, 83 documents, 365 records (362 active), 365 citations, 365 versions, 60 WHO provenance rows. No L012 candidate records are present.

Current local publication gates allow 264 commercial records and 324 approved-noncommercial records; WHO's 60 records are excluded commercially. Six existing NHS documents remain REVIEW_REQUIRED and withheld; this check does not approve them. No rights decision or API key changed.

Live production readiness returned 200, connected, 25 cancers and 11 registry sources. Live public coverage exactly matches the local public-coverage metadata, including all per-cancer coverage entries: 264 records, 29 contributing documents, 10 contributing sources. One exact saved fact matches local text, identity, attribution and source links. The live OpenAPI endpoint returns 200 with 18 paths including admin routes. No new-content candidate is needed to explain the observed public counts.

## Unknowns and actual next gate

Full direct Neon/private-table/schema parity is NOT VERIFIED because no database connection is configured in this session. Public agreement is stronger than an assumption but is not an exact private database manifest comparison. No synchronization was run.

Live timing needs release attention: initial readiness 34.40 seconds; warm readiness 0.63 seconds; coverage first timed out, then returned in 17.75 seconds; one fact lookup returned in 2.51 seconds. This is a small functional observation, not a load or capacity test, and no performance SLO was invented. Do not mistake healthy readiness for acceptable consumer latency.

Proceed with fixed-data release validation, starting with response latency and current application/schema/configuration checks, then documentation/public contract and RapidAPI packaging for the actual available coverage. Existing uncommitted NCI candidate code must stay out of this release unless separately selected and reviewed; no code was reverted, merged or deployed here. Recovery/monitoring/rate-limit acceptance cannot be inferred from this data check; refresh their release evidence as needed without reopening cancer-content review.

No code, corpus, source permission, deployment or task status was changed. Public requests may update ordinary ephemeral request counters. All reads of the local database used read-only mode. Evidence: LOCAL-CORPUS.json, LIVE-HTTP.json, LIVE-WARM.json, LOCAL-PUBLIC-COVERAGE.json and COMPARISON.json in this folder.

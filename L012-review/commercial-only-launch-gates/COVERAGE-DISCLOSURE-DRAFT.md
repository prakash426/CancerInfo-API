# Coverage disclosure draft (copy-ready, unapproved)

Status: draft for owner review only. Verified counts dated 23 November 2026. Do not publish without approval.

Correction note, 23 November 2026: replaced in depth phrasing with ovarian-focused coverage; kept all verified counts; added exact evidence for category and country labels; qualified the provenance sentence because response fields are optional in the contract and only sampled records were observed; added the jurisdiction caveat from the public response contract. Nothing here is published or approved by this edit.

## Short listing copy

Source-attributed cancer information API. This v1 offers ovarian-focused coverage (251 records across 27 reported categories) with introductory US records for breast (4), colorectal (3), lung (2), prostate (2), and pancreatic (2) cancers: 264 records total. Nineteen of 25 registered cancers currently return zero records. Sampled records carry source citations with attribution text and reuse conditions. Informational use only; not medical advice. WHO content is not included in this release.

## README/usage paragraph

Coverage as of 23 November 2026: 264 commercially eligible records across 6 of 25 registered cancers. Ovarian cancer accounts for 251 records spanning 27 reported categories; breast, colorectal, lung, prostate, and pancreatic cancers have 2 to 4 introductory US records each. The remaining 19 registered cancers return empty coverage honestly. Record counts are not unique clinical-fact counts and do not imply complete topic coverage or clinical depth in any category. Category and country labels below are exactly as reported by `GET /v1/coverage`; country labels describe record coverage, not proof of universal clinical applicability. WHO records are excluded from commercial responses pending clarification; a marketplace subscription does not enable WHO access.

## Per-cancer counts

| Cancer | Records | Reported categories |
|---|---|---|
| Ovarian cancer | 251 | 27 |
| Breast Cancer | 4 | 4 (overview, screening, symptoms, treatment; US) |
| Colorectal Cancer | 3 | 3 (overview, screening, symptoms; US) |
| Lung Cancer | 2 | 2 (overview, symptoms; US) |
| Prostate Cancer | 2 | 2 (overview, symptoms; US) |
| Pancreatic Cancer | 2 | 2 (overview, symptoms; US) |
| Bladder, brain/CNS, cervical, hodgkin, kidney, leukaemia, lip-oral, liver, melanoma, mesothelioma, NHL, NMSC, oesophageal, penile, salivary, stomach, thyroid, uterine, vaginal (19) | 0 each | 0 |

Country detail: the five introductory cancers each report countries `["US"]`; ovarian reports `["AU", "CA", "GB", "GLOBAL", "NL", "NZ", "US"]`. Overall coverage reports 29 contributing documents and 10 contributing sources.

## Evidence for each claim (do not publish this section)

* Counts and per-cancer records: `L012-review/commercial-only-launch-gates/LIVE-COVERAGE-RECHECK.json` (live, 23 Nov 2026, matches the 25/264/29/10 baseline).
* Reported categories and country labels: `L012-review/fixed-data-launch-final-check/LIVE-SMOKE.json` (live public coverage body, 23 Nov 2026) cross checked with `L012-review/live-corpus-launch-check/LOCAL-PUBLIC-COVERAGE.json` (exact match per `COMPARISON.json`).
* Jurisdiction caveat: `docs/PUBLIC_RESPONSE_CONTRACT.md` (country personalizes citation selection; this is not proof of universal clinical applicability).
* Provenance wording: sampled ovarian overview record in `L012-review/fixed-data-launch-final-check/LIVE-SMOKE-EXTRA.json` shows `sources` with `attribution_text` and `reuse_conditions`; the schema defines both fields as optional (`app/schemas/content.py`), so presence is stated for sampled records only, not asserted for every record.
* WHO exclusion: `L012-review/live-who-filter-check/RESULTS.md` and `LIVE-FILTER-RESULTS.json` (7 negative checks, allowlist absent).

## Proposed insertion locations

* RapidAPI listing long description: short listing copy.
* README API/coverage section: usage paragraph.
* `docs/ACCESS_AND_USAGE.md`: usage paragraph plus this table.
* `rapidapi/rapidapi-openapi.json` info description: append one-line scope pointer to `/v1/coverage`.

# Reconciliation evidence, 23 November 2026 (sanitized)

This file records the exact artifact checks behind the 23 November 2026 reconciliation pass. It contains names, counts, and references only. No credentials, hashes of secrets, environment values, or key material appear here. Original evidence files were not overwritten.

## 1. Deployed revision resolution

* `L012-review/live-who-filter-check/RENDER-CONFIG-CHECK.json` (checked 2026-11-23): service `CancerInfo-API`, service id `srv-daqvtsnavr4c73f892o0`, environment Production, origin `https://cancerinfo-api.onrender.com`, last successfully deployed commit observed `cc704d93c77ade72b2f49cc4e61bba38a75be97a`.
* Git check this pass: `be3984d` is an ancestor of `cc704d9`; `origin/main` resolves to `cc704d9` and `origin/launch_blockers` to `be3984d` (local `main` ref is stale at `d789ea1`). Deployed code therefore includes everything in local HEAD plus the 4 Nov main portal and docs commits.
* Same JSON records variable names only (`ADMIN_API_KEY`, `DATABASE_URL`, `ENVIRONMENT`, `TRUST_RENDER_CF_CONNECTING_IP`, `TRUSTED_PROXY_CIDRS`), zero linked environment groups, zero secret files, zero changes, and `NONCOMMERCIAL_API_KEY_SHA256` absent. Name presence was treated as presence only.
* Not recorded anywhere reviewed: deployment time, image digest, live schema revision, rotation/change history.

## 2. Coverage counts, categories, and countries

* Counts: `L012-review/commercial-only-launch-gates/LIVE-COVERAGE-RECHECK.json` gives 25 cancers, 264 records, 29 documents, 10 sources, matching the baseline; per-cancer records match the 251/4/3/2/2/2 split with 19 zeros.
* Categories and countries: `L012-review/fixed-data-launch-final-check/LIVE-SMOKE.json` (live, 23 Nov 2026) lists 27 `categories_available`; ovarian covers all 27; breast covers 4, colorectal 3, lung/prostate/pancreatic 2 each; the five small cancers each report countries `["US"]`; ovarian reports 7 country codes including `GLOBAL`. `L012-review/live-corpus-launch-check/LOCAL-PUBLIC-COVERAGE.json` carries identical values, and `COMPARISON.json` records an exact public coverage match.
* Jurisdiction caveat: `docs/PUBLIC_RESPONSE_CONTRACT.md` states country personalization is citation selection, not proof of universal clinical applicability.

## 3. Provenance field optionality

* `app/schemas/content.py` defines `attribution_text` and `reuse_conditions` as optional on `ProvenanceSourceOut` and `CorroboratingSourceOut`.
* `L012-review/fixed-data-launch-final-check/LIVE-SMOKE-EXTRA.json` shows a live ovarian record whose `sources` entry carries both fields populated. Provenance claims are therefore worded for sampled records, not asserted for every record.

## 4. Source attribution wording matches

* NCI wording matches `policies/publication-20261102.json` (`attribution_text` and `reuse_restrictions`) and the live sample above.
* NHS wording matches `policies/nhs-cdc-excerpts-20261102.json` (OGL v3.0 notice, copy date and link, no endorsement, no specific charge) and `docs/NHS_CDC_PUBLICATION.md`, which names the official NHS and CDC policy URLs reviewed on 2 Nov 2026.

## 5. Credential rotation record search

* Searched `docs/` and `L012-review/` for rotation records. Found only the standing instruction in `docs/ADMIN_VERIFICATION_AND_RENDER_RELEASE.md` and the uncorrected readiness claim. No dated rotation execution log exists in the reviewed evidence.
* No secret value, hash, or environment value was read, tested, or stored during this search.

## 6. Recovery, monitoring, and rate behavior pointers

* Nearest restore evidence: `docs/ACCESS_RATE_READINESS_VALIDATION.md` (2 Nov 2026) isolated restore of a retained pre-publication backup with 0006 upgrade, downgrade, and reupgrade and unchanged corpus values. Predates the current 365 stored record corpus and the `cc704d9` artifact; no image digest or full app rollback drill on record.
* Monitoring: `docs/ACCESS_RATE_READINESS.md` states external alerts, incident ownership, staging load acceptance, and a rollback drill remain separate work; `docs/CODEBASE_ATLAS.md` identifies no production monitoring service.
* Rate behavior: only pre-production limiter tests on record (same validation doc); the older admin release document describes live schema 0005, but that historical claim does not establish the current live schema or absence of the 0006 table; no live 429 or two-client observation found in the 23 Nov smoke, warm, or filter evidence.

## 7. Dashboard and network activity in this pass

* Render dashboard: not re-inspected (no browser session available here; new sessions prohibited). Reused the same day authenticated record cited in section 1.
* RapidAPI provider dashboard: not accessible here. No draft, visibility, upstream, import, auth, or plan facts verified from primary evidence.
* Public export artifact: `rapidapi/rapidapi-openapi.json` holds 15 public GET paths, server `https://cancerinfo-api.onrender.com`, no admin routes. Its info description still opens with free and global phrasing that `docs/ACCESS_AND_USAGE.md` has superseded; flagged for the owner, not changed here.
* New HTTP calls made: 0. Same day evidence reused: `LIVE-SMOKE.json`, `LIVE-SMOKE-EXTRA.json`, `LIVE-FILTER-RESULTS.json`, `LIVE-COVERAGE-RECHECK.json`, `LIVE-HTTP.json`, `LIVE-WARM.json` (all 23 Nov 2026).

## Direct correction, 23 November 2026

Current live schema is unverified. The prior claim that live lacks the shared accounting table was unsupported. The identified deployed commit includes 0006 and production schema verification; these code facts do not substitute for direct current database evidence. See `OPERATIONAL-EVIDENCE-FOLLOWUP.md`.

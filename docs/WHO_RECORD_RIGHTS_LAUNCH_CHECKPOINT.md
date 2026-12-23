# WHO record-level rights: P0 launch checkpoint

## December 21 staging verification

PR #37 merged into `launch_blockers` at `05bb067ec44605c358e5d6d5f576784df25e0825`. Render reported this revision live on cancerinfo-api-staging at 03:13 UTC on December 22 (December 21 Central). Health and readiness returned HTTP 200 and database connected. The staging service uses production-mode startup settings. Neon staging was checked separately on its non-default branch at schema `0006_shared_rate_limits`.

| Read-only check | Observed result |
|---|---|
| 60 original WHO IDs | Five absent, 13 inactive, 38 active and withheld, four active with matching approved status and individual receipt entries |
| 32 original documents | Four eligible and 28 under review. Six active withheld facts share eligible documents, including #23 alongside approved #22 |
| Eight quality findings | #16 and #51–54 absent. #21 and #24 quality holds, #1/#17/#19/#28/#34/#42/#45/#57 IARC holds, #23/#58 upstream holds |
| 13 NCI replacement IDs | All active with eligible documents |
| Direct staging GET /v1/facts across all 73 IDs in two batches per case | Default and synthetic invalid key each returned HTTP 200, COMMERCIAL, exactly the 13 NCI IDs and no WHO IDs. Default warnings empty. Invalid key produced NONCOMMERCIAL_ACCESS_DENIED |

**Pending for L034** — Repeat the private RapidAPI [released-phase checks](L009_STAGING_RUNBOOK.md#released-phase-verification) on this deployment. The prior PR #36 gateway pass is historical. Keep the [IARC/GCO release gate](IARC_GCO_LAUNCH_GATE.md) open for wider route and publication checks.

No reimport or restoration is needed for this deployment. Before a future import remove the five excluded entries from the private package, recompute inventory counts, check one cancer slug per ID across URLs and validate offline. Keep all 12 affected surviving facts withheld. Never replay historical approvals.

## Historical December 20 evidence

The following is the pre-release record. The four document restorations have already occurred. Do not repeat the historical transaction or checklist.

**As of December 20, 2026 (US Central time).** Staging-only remediation; PR #36 targets `launch_blockers`. The production database, `main`, and hosted production deployment have not been changed. The PR is not merged. The document hold is deliberately retained until the new application is verified on staging.

### December 20 audit reconciliation

| Latest disposition | Original audit count | Active WHO originals | API delivery now | Required next action |
|---|---:|---:|---|---|
| `withheld_iarc` | 24 | 24 | No | Hold; do not contact or attempt to circumvent IARC terms. Direct links only. |
| `withheld_upstream` | 8 | 8 | No | Establish exact upstream rights or separately cleared replacements; includes two hepatitis estimates reassessed from candidates. |
| `withheld_context` | 4 | 4 | No | Separate unrelated geography, screening targets, precancer vs invasive cancer, or emergency-specific guidance before a new review. |
| `withheld_quality` | 2 | 2 | No | Address original taxonomy findings in a separate quality workflow. |
| `approved_noncommercial` | 4 | 4 | No (document hold) | Verify deployment and exact audit receipts; restore only the four associated document decisions when authorized. |
| `replaced_inactive` | 13 | 0 | Original no; NCI replacements eligible | Preserve inactive original provenance and independently sourced NCI replacements. |
| Permanently removed | 5 | 0 | No | Preserve private backup/audit trail; do not recover into publishable corpus. |
| Total | 60 | 42 | Zero WHO | 55 surviving original records; 13 NCI replacements are separate records. |

Review applies to the exact fact, not all content on a page. Four assessed candidates cover qualitative asbestos/mesothelioma information, the descriptive usual mammography age range, generic childhood leukaemias, and age-specific radioiodine thyroid risk. The source pages remain cited and limitations are retained. WHO's 2026 hepatitis technical appendix identifies the CDA Foundation/Polaris Observatory as an upstream supplier of modeled hepatitis datasets; the related two records now remain withheld. No third-party permission is inferred. The internal audit workbook holds the individual evidence and decisions. WHO copyright policy: https://www.who.int/about/policies/publishing/copyright. Hepatitis technical appendix: https://cdn.who.int/media/docs/default-source/hq-hiv-hepatitis-and-stis-library/global-hepatitis-report-2026---online-technical-appendix.pdf.

## Enforced publication rule

The existing document gate is necessary but insufficient. Any record linked to WHO or carrying WHO provenance must also have `rights_review_status=approved_noncommercial` and a `WHO_STRUCTURED_FACT` review in the document's existing `publication_record_reviews` JSON. The receipt binds the exact text and quote hashes, citation/source/document IDs and URL, document content hash, timestamp, record version, classification and provenance context. Reviewer, review date, permission reference, evidence URL and decision notes are mandatory. Changing the snapshot invalidates the clearance. Missing, unknown or unresolved status and stale or malformed receipts fail closed. WHO consensus without fact-level source identity and unreviewed historical versions remain withheld. Every citation still must pass its document gate, and source metrics count only eligible records/documents. No schema migration or new subscriber permissions are required.

The default/commercial path cannot return WHO facts, even if someone incorrectly enables commercial document permissions. Noncommercial use requires both the trusted gateway identity and matching assigned CancerInfo API key for the exact subscriber. A wrong subscriber, proxy or key falls back to commercial; a valid key does not override any rights decision. Attribution and the existing WHO permission limitations remain mandatory.

## Executed staging changes and verification

1. Before changing facts, placed the 32 affected WHO source documents on reversible `REVIEW_REQUIRED` hold. No unrelated active facts or consensus citations were tied to those document IDs.
2. Implemented and tested the record gate, opened PR #36 without merging. Local full regression: 382 passed, 10 skipped; separate PostgreSQL CI is required.
3. Reconciled all 60 audit identities against staging. Archived the five inactive deletion targets privately, verified their dependent rows, and used one guarded transaction to update 55 provenance decisions, store four exact receipts, and delete five records plus their five citations, five versions and five provenance rows. No source documents or other records were deleted. Post-commit read confirmed 42 active WHO originals, 13 inactive originals, 32 held documents, four receipt-bearing documents, and zero active WHO facts with document status ELIGIBLE.
4. Exported a read-only staging snapshot of the 55 surviving WHO originals and 13 NCI replacements into a disposable local SQLite database. Exercised HTTP `/v1/facts` with no key, a wrong subscriber and the correct synthetic gateway/subscriber/key. All 60 original IDs (including the five missing) and all 13 replacement IDs were exercised in each scenario.

| Isolated rehearsal scenario | Default/commercial WHO / NCI | Wrong subscriber WHO / NCI | Approved noncommercial WHO / NCI |
|---|---|---|---|
| Actual staging holds | 0 / 13 | 0 / 13 | 0 / 13 |
| Stress: all audited WHO document holds lifted in copy only | 0 / 13 | 0 / 13 | 4 / 13 |
| Intended release: only four receipt-bearing docs restored in copy | 0 / 13 | 0 / 13 | 4 / 13 |

These are actual staged fact inputs tested against the new branch locally. They are not a hosted Render/RapidAPI test; the PR has not been merged or deployed. No live key was generated, collected, or exposed.

### Historical pre-restoration checklist (already superseded)

- [ ] Verify green PR checks, including PostgreSQL, and owner merge into `launch_blockers`. Do not merge to `main` or deploy production.
- [ ] Deploy the accepted integration commit to Render staging; verify health/readiness, exact commit and expected schema. Confirm the existing WHO document hold is still intact.
- [ ] Through RapidAPI validate default/commercial, the correctly assigned noncommercial key, no key, wrong key, and a key used by the wrong subscriber. All WHO facts must be absent while held. All 13 NCI replacements must remain reachable as appropriate to the endpoint.
- [ ] Only after those checks, authorize a guarded staging update restoring document `ELIGIBLE` for the four receipt-bearing documents, preserving all rights flags. Keep all other WHO documents held. Re-run both access paths against all audit IDs and search/profile/sections/coverage/source metrics and history. Expected WHO count: 0 default or wrong key, exactly four approved noncommercial, zero withheld or inactive/deleted; NCI replacements: 13. If any negative assertion fails, immediately restore the document hold. Record evidence and new commit.
- [ ] Complete separate quality findings and any context/upstream reviews before introducing additional facts. Do not silently reactivate inactive originals or replay the superseded document-only manifest. Any future production database changes/deployment require separate owner authorization and a verified backup and plan.

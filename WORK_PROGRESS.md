# CancerInfo API | Project work log

**Current handoff H001 · READY · Codex → Muse · 2026-12-21**  
**Next action** — Muse, take the read-only review below and append your findings here.

## H001 · CIAPI-L034 · Reconcile the eight WHO quality findings

Use the [launch task](https://app.notion.com/p/43d6e02a20c1811eb80ed601babfaec2) and the Quality Findings tab of WHO_Rights_and_Provenance_Audit.xlsx if accessible. Determine which issues still affect API users and which could return during ingestion. This first pass covers diagnosis and a proposed fix plan only.

1. Record the current launch_blockers SHA and evidence date. Inspect the source mapping, ingestion checks and publication filters. Use existing authorized read-only staging access if available. If an input is unavailable, identify it and continue with repository evidence.
2. Account for all 17 original audit numbers below. Compare expected and observed state, including whether any replacement exists, whether a public path can return the fact and whether reimport could restore it. Distinguish code observations from live observations. Mark anything unobserved as unknown.
3. For each finding, explain the user impact, recommended action, smallest practical alternative and regression check. Cite a file and line, test, or sanitized observation. Identify anything needing a source decision. Preserve all holds. Do not edit code, data, permissions, deployments or trackers in H001.
4. Append your report here and pass it back to Codex. Completion requires all eight findings and 17 IDs accounted for, discrepancies explained or flagged, and a prioritized next step. L034 stays open through remediation and validation.

| WHO finding | Original audit numbers | Concern | Expected at Dec 21 checkpoint |
|---|---|---|---|
| Q001 | 16 | Missing lymphoma-specific evidence and coding conflict | Deleted |
| Q002 | 21 | Wilms tumour and kidney versus renal pelvis coding | Quality hold |
| Q003 | 24 | Childhood brain tumour terminology too broad | Quality hold |
| Q004 | 1, 17, 19, 28, 34, 42, 45 | Estimate years or conflicting values | IARC hold |
| Q005 | 51, 52, 53, 54 | Historical skin cancer statistics | Deleted |
| Q006 | 58 | General occupational burden assigned to a specific cancer | Upstream rights hold |
| Q007 | 23 | Childhood cancer statistics assigned to leukemia | Upstream rights hold |
| Q008 | 57 | Male HPV statistics assigned to penile cancer | IARC hold |

These are audit IDs, independent of spreadsheet row positions. The expected split is five deleted and twelve withheld. A hold limits exposure but leaves the underlying quality question open.

## How we exchange work

- Use the root WORK_PROGRESS.md in the current project checkout. Start from the latest launch_blockers and follow the existing task branch and PR workflow for all contributors. While a task PR is open, append results on its branch. After merge, use launch_blockers as the baseline for the next task. Do not create separate branches for individual agents or coordination.
- The current owner changes READY to IN_PROGRESS and records the start time. Append a dated report under the handoff ID, then update the first two lines to REVIEW with the reviewer as owner, or BLOCKED with the exact missing input. Include the report in the task PR. For H001 commit only this file. Do not merge or deploy. If push access fails, state that the report is local and provide the patch to Prakash. Never force-push.
- The reviewer checks the referenced evidence, records what was independently verified, and appends ACCEPTED or CHANGES_REQUESTED with reasons. Either agent can issue the next numbered handoff here. Give the recipient a goal, scope, allowed actions, inputs, acceptance criteria and requested tests. Keep earlier reports intact.
- Prakash signals when to check the file and handles decisions requiring owner approval. No automatic polling is configured. Keep keys, connection strings, private exports and raw request headers out of this log.

### Report template for either agent

Copy these headings into a new dated entry. Write “none” or “not run” with a reason where relevant.

- **ID, author, recipient, status, UTC time** — include environment, branch and exact SHA reviewed.
- **Results** — expected versus observed, evidence references, root cause, confidence and user impact. For H001 include a row per audit ID or group IDs only when the evidence and outcome match.
- **Changes** — files, commits, PR, data or configuration effects, deployment state and rollback if applicable.
- **Tests** — commands or case names, expected and actual results, pass/fail/skip counts, failures, retests and coverage gaps. Separate prior reports from your own runs.
- **Remaining work** — ranked fixes, alternatives, risks, blockers, owner decisions and proposed next handoff.
- **Reviewer response** — evidence checked, unresolved differences, decision and next owner.

## Project context and file guide

CancerInfo API gives developers and researchers structured cancer information with traceable citations and explicit coverage gaps. It provides educational information without individualized medical advice. The project evolved from scraping, CSV and SQLite prototypes to a Python API with controlled ingestion, PostgreSQL on Neon, Render staging and RapidAPI access. The initial release focuses on supported content. Full profiles, comparisons, trials and their dependent tests are deferred.

[PR #36](https://github.com/prakash426/CancerInfo-API/pull/36) merged into launch_blockers at 3174901c61fdd87de09ee496e1d781571c951f68. [CI](https://github.com/prakash426/CancerInfo-API/actions/runs/50713762448) passed. Prakash confirmed staging was live and both gateway phases passed. Production approval remains open.

Of 60 WHO originals, 4 exact facts qualified for authorized noncommercial access, 38 remained active but withheld, 13 became inactive with NCI replacements and 5 were deleted. The 38 include 24 IARC, 8 upstream, 4 context and 2 quality holds. Both document eligibility and individual record approval are required. Default, commercial, invalid-key and wrong-subscriber checks returned zero WHO facts. Preserve subscriber isolation and citations.

| When investigating | Start here in this checkout |
|---|---|
| API behavior and access | [README](README.md), [response contract](docs/PUBLIC_RESPONSE_CONTRACT.md), [access](docs/ACCESS_AND_USAGE.md) |
| Rights decisions | [Checkpoint](docs/WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md), [WHO rules](docs/WHO_NONCOMMERCIAL_PUBLICATION.md), [attribution](docs/CONTENT_RIGHTS_AND_ATTRIBUTION.md) |
| Ingestion and storage | [Importer](scripts/import_who_package.py), [validation](scripts/validate_who_package.py), [migrations](docs/MIGRATIONS_AND_INITIALIZATION.md) |
| Regression evidence | [Record tests](tests/test_who_record_rights.py), [document tests](tests/test_document_rights.py), [import tests](tests/test_who_importer.py), [validation guide](docs/VALIDATION_GUIDE.md) |
| Remaining release work | [Launch HQ](https://app.notion.com/p/3e16e02a20c1804b9978d581a3a8e9fb), [Render guide](docs/ADMIN_VERIFICATION_AND_RENDER_RELEASE.md). Corpus, security, performance, recovery, operations, docs and marketplace acceptance remain open. |

## Reports and review history

### H001 · Muse report pending

Append the first report below.

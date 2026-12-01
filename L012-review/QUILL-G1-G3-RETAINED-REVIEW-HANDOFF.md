# Quill: execute G1–G3 from retained evidence only

Execute one bounded review of the 16 cells below. No retrieval of any kind, including rights pages or live URL checks. Do not execute G4/G5. Do not change code, corpus/database, permissions/approval flags, deployments, task statuses, existing reports or evidence. New review outputs only.

## Exact inputs

Use each cell's exact candidate list, scope, acceptance test and stop rule in:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/completion-plan-24/PLAN.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/completion-plan-24/PLAN.md`

Actual retained passage text and stored hashes:
`/Users/prakash/.codex/visualizations/2026/11/14/01a1db50-bf28-7581-aeb3-cd9219a2f980/L012-missing-coverage-plan/retained-passage-index.json`

Current profile outcomes and settled evidence identities:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/matrix-reconciled/COVERAGE-25.json`

D1-approved exact eligible texts, conditions and companion labels:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/ELIGIBLE-TEXT-MANIFEST.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/RIGHTS-APPROVAL-PACKET.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/RIGHTS-ADDENDUM.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/COMPANION-APPLICATIONS.json`

Other settled reviews:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/QUILL-L012-DECISIONS.md`

## Scope: 16 cells

G1: retained NHS support-section review (11 cells)

- C01-R07, RET-001: Bladder cancer / Supportive care.
- C06-R07, RET-011: Hodgkin lymphoma / Supportive care.
- C08-R07, RET-014: Leukaemia / Supportive care.
- C10-R07, RET-017: Liver cancer / Supportive care.
- C12-R07, RET-021: Melanoma of skin / Supportive care.
- C13-R07, RET-023: Malignant mesothelioma / Supportive care.
- C14-R07, RET-025: Non-Hodgkin lymphoma / Supportive care.
- C16-R07, RET-027: Oesophageal cancer / Supportive care.
- C19-R07, RET-033: Penile cancer / Supportive care.
- C20-R07, RET-035: Prostate Cancer / Supportive care.
- C25-R07, RET-042: Vaginal cancer / Supportive care.

G2: retained NCI living-with review (breast) (1 cells)

- C03-R07, RET-006: Breast Cancer / Supportive care.

G3: retained PDQ/NCI modality-section review (effects) (4 cells)

- C07-R08, RET-013: Kidney cancer / Side effects.
- C10-R08, RET-018: Liver cancer / Side effects.
- C12-R08, RET-022: Melanoma of skin / Side effects.
- C23-R08, RET-039: Thyroid cancer / Side effects.

## Review procedure

1. Read each listed retained section once in full against its planned acceptance test. Do not restart general archive searches or repeat already completed reviews. Missing/unavailable candidate text becomes a documented gap; do not browse to replace it.
2. Preserve the exact candidate ID, stored lineage hash, source URL, heading/locator and recorded dates. If copying text to a new review file, compute that file's SHA-256 and byte count separately; normalized display text may differ from the original stored hash. Never claim a byte match without verifying it.
3. Identify the actual practical explanation or treatment effects. Navigation, charity lists, trial pointers, merely naming a problem and treatment-modality lists without effects do not satisfy the minimum. No target number of successful cells is required.
4. Apply settled companion rules with demonstrated applicability. Preserve adult/subtype/stage/histology/modality/country limits. A general passage is a labelled companion, not cancer-specific evidence. Keep all already accepted primaries and companions intact.
5. For G3, verify exact scope: RCC versus childhood kidney; primary liver versus bile duct; melanoma immunotherapy/targeted treatment versus a palliative-only slice; thyroid surgery/hormone/radioiodine versus external-beam settings. Do not promote wrong-cancer or wrong-modality content because it shares a document. For melanoma explain whether existing retained core-therapy evidence resolves its flagged criterion question; otherwise retain that precise uncertainty without inventing a rule.
6. Decide separately whether a passage is Suitable, Suitable with exact limits, Insufficient, or Unresolved, and whether its combination with accepted evidence actually closes the cell's minimum. A useful narrow passage can leave the broader minimum open. Record coverage as meets, meets with limits, or remains unmet, with exact reasoning and remaining breadth.
7. No new rights grant follows from content suitability. Reuse recorded rights evidence and conditions; missing exact-use approval remains pending for this newly selected use/version. Do not re-ask settled approvals or initiate new rights research.

## D1 and protected decisions

D1 is settled: on 22 November 2026 the owner approved the 34 exact eligible texts with their limits and conditions. Historical Pending wording in the base packet is not a reason to ask again. This review neither changes their bytes nor grants D1 to previously unapproved retained material. Batch-01 approval remains settled. Preserve C07-R05/C22-R03 holds, C18-R05 pairing, all accepted limits, the 125 conditional dispositions and the other eight minimum-gap cells.

## Separate outputs

Create only:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/completion-plan-24/G1-G3-results/`

Save RESULTS.md, EVIDENCE.json, COVERAGE-DELTA.json and VERIFICATION.json. Optional copied retained passages belong in a retained-excerpts subfolder and must be marked local copies, not newly retrieved evidence. If the output folder already exists, inspect it and preserve prior evidence; add a versioned result rather than overwrite originals.

For every one of the 16 cells record review/RET IDs, examined candidates and exact hashes/locators, passage suitability, selected roles, applicability, required labels/limits, minimum outcome, remaining gap, and independent rights/approval/publication state. Record each listed candidate's disposition or explicit unavailability, not just the winning passage.

COVERAGE-DELTA.json must show before/after cell outcomes against the fixed 86 meet / 90 with limits / 24 unmet baseline, without modifying the original matrix. Recalculate tentative 25-profile evidence readiness only where these results support it; identify any dependency on new content/use approval, existing publication holds or implementation. Do not claim launch readiness. Unexamined cells retain their recorded outcomes.

Verify exactly 16 unique cell outcomes, all planned references accounted for, copied-file hashes/bytes, preserved D1 hashes and unchanged protected originals/database. Explain any genuine criterion conflict immediately and continue unaffected cells. An insufficient result completes that review item; do not loop or automatically start G4/G5.

Return output paths, how many minima genuinely close, remaining minimum gaps, candidate-specific approval needs and the precise proposed next batch. Stop after G1–G3. No retrieval, code/corpus/permission changes, imports, deployments or task-status updates.

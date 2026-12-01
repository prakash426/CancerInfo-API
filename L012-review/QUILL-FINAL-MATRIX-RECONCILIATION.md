# Quill: fix evidence links and recalculate the 25-profile matrix

Complete one targeted matrix correction using existing evidence only. No network retrieval, including rights pages. Do not change code, corpus/database, permissions/approval flags, deployments, task statuses, accepted passage verdicts/limits, original evidence, eligible text bytes or previous reports. New review artifacts only. Do not restart retrieval or passage review.

## Exact inputs

Matrix to correct, preserved as history:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/COVERAGE-25.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/COVERAGE-25.md`

Existing candidate/hash authority:
`/Users/prakash/.codex/visualizations/2026/11/14/01a1db50-bf28-7581-aeb3-cd9219a2f980/L012-reconciled-review/selection-ledger.json`
`/Users/prakash/.codex/visualizations/2026/11/14/01a1db50-bf28-7581-aeb3-cd9219a2f980/L012-missing-coverage-plan/retained-passage-index.json`

Later confirmed selections, primary switches and limits:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/QUILL-L012-DECISIONS.md`

Batch-01 owner-approved eligible hashes:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/retrieval-batch-01/nci-eligible-candidates/NCI-APPROVAL-PACKET.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/retrieval-batch-01/implementation/PUBLICATION-GATES.json`

Remaining-work candidates and scope evidence:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/LEDGER.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/ELIGIBLE-TEXT-MANIFEST.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/RIGHTS-APPROVAL-PACKET.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/COMPANION-APPLICATIONS.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/RIGHTS-ADDENDUM.json`

Source scopes and criteria history:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/L012-REMAINING-WORK-QUEUE.json`
`/Users/prakash/.codex/visualizations/2026/11/14/01a1db50-bf28-7581-aeb3-cd9219a2f980/L012-missing-coverage-plan/DECISION_REGISTER.md`

Older pending wording in historical files does not reopen later settled approvals. A still-unaccepted draft criterion is not a mandatory launch requirement.

## 1. Restore exact evidence identity

The current matrix has original_candidate and original_hash null in all 200 cells. Join each original review_id to selection-ledger.json, using its actual original_candidate object fields candidate_id and sha256. Do not assume different field names or parse IDs from free text when structured evidence exists.

Preserve the original evidence identity separately from the current selected primary, replacement, primary-switch companion and other accepted/new companions. Apply confirmed later decisions without overwriting lineage. Use the batch-01 eligible hashes for its four approved versions, and the 34-version manifest for current new eligible candidates; do not confuse raw-evidence hashes with eligible hashes.

For every evidence item record candidate ID, role, source URL, exact hash kind/value, evidence path or immutable existing locator, approval state, accepted limits and the record establishing its selection. Companion applications must link to exact companion IDs/hashes and therapy/setting evidence, not only prose such as chemo offered.

Verify retained references against the stored index. Verify saved original/eligible files against their recorded byte hashes where files exist. Do not re-hash normalized display text and mislabel it as the original stored hash. An actually missing reference gets an explicit reason, never an unexplained null or invented ID.

Preserve the already-observed C22-R03 erratum: QUILL item 24 has a mistyped 63-character hash; use the verified stored 64-character hash from the index and retain the erratum note. Do not edit the protected decisions report. Both publication holds remain in force.

## 2. Apply the settled rule consistently

Substantive general official material may count as a labelled companion where applicability to the particular cancer, treatment, audience and setting is demonstrated. It never becomes cancer-specific evidence. Missing disease-specific depth stays disclosed, but is not automatically a failed minimum.

Remove the blanket disease-specific-only minimum currently used to classify all 19 side-effects cells as failed. It has no cited owner decision establishing it over the settled companion rule. Reassess those cells against their actual offered therapy/setting and the existing chemo/radiation companion evidence. Do not automatically pass all 19 either: a real unmatched modality, unaddressed required scope, insufficient explanation or unsupported applicability can remain unmet.

Apply the same principle to supportive care using the existing 17 chemo-fatigue applications and six exclusions. Practical transport/rest/meals-childcare advice is substantive narrow support; navigation and merely naming a problem are not. Do not silently widen a narrow companion into broader symptom management or erase an explicit unmet requirement. Preserve the recorded broader gaps for bladder and other profiles even when a permitted companion satisfies a narrower minimum.

Use identical reasoning across profiles. Existing accepted general-context/limited passages remain accepted; do not demand richer disease-specific detail from a new companion solely because it is new. Equally, do not infer minimum coverage simply from an earlier passage verdict: explain the evidence combination against the actual recorded criterion.

For each changed cell record the existing criterion/decision reference, previous outcome, corrected reasoning, evidence scope satisfied, exact remaining breadth/minimum gap and corrected outcome. If a criterion is genuinely unspecified, mark that narrow uncertainty and explain why it matters. Do not invent a stricter rule, assume a weaker rule, or reopen the 25-profile goal.

## 3. Recalculate all profiles from the corrected cells

Keep 25 profiles and eight existing topics per profile: overview, symptoms, risk factors, diagnosis, staging, treatment, supportive care and side effects. Maintain exactly 200 original review IDs. Do not expand to all 37 categories or restart the 125 conditional checks.

Use cell outcomes: Meets minimum; Meets minimum with stated limits; Unmet minimum; or Not demonstrated. Record a separate criterion-uncertainty flag if necessary. Count a profile as evidence-ready only if every required minimum is demonstrated, including legitimate limited companions, with no unresolved criterion affecting that conclusion.

Keep three questions separate: evidence adequate for the minimum, exact content/use approved, and publication technically cleared. State whether each profile's evidence readiness depends on pending D1 candidates. Batch-01 approval stays settled; D1 remains Pending for the new 34 hashes. No content approval or launch readiness is inferred from this recalculation.

The earlier 86/75/39 totals and pancreatic-only conclusion are provisional. Derive new totals from corrected evidence and rules; do not preserve them as targets. Report richer disease-specific depth separately from true minimum failures. Distinguish publication holds and missing implementation from content coverage.

## New outputs and stopping rule

Create only:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/remaining-work/reconciliation/profile-check/matrix-reconciled/`

Save COVERAGE-25.json, COVERAGE-25.md, CHANGES.json, VERIFICATION.json and RESULTS.md there. The new matrix supersedes earlier matrix conclusions only; source evidence and accepted reviews remain unchanged. Link the existing 34-hash packet plus addendum and the corrected applicability results rather than start another approval packet.

Verify: 200 unique cells, 25 unique profiles, eight topics per profile; every claimed original/primary/companion reference resolves; saved file hashes match; limits and held-source flags survive; profile and cell totals reconcile; original eligible/evidence/database bytes remain unchanged. Report actual verification failures honestly.

Return the corrected totals, evidence-ready profiles with any D1 dependencies, true unmet minima, remaining broader gaps and only genuine unresolved owner decisions. Do not ask again whether companions are allowed. Stop after this correction; do not retrieve, edit clinical texts, implement, import, change permissions or update statuses.

# Reconciliation results: L012 remaining work (58 requests, 125 checks)

Date: 2026-11-22. Folder: `reconciliation/`. Machine ledger: [LEDGER.json](./LEDGER.json).
Original synthesis ([LEDGER.json](../LEDGER.json), [OWNER-DECISIONS.md](../OWNER-DECISIONS.md)) is preserved as history; this packet reconciles it without reopening accepted content.

## Before snapshot (preserved)

19 Suitable with exact limits (4 core, 15 breadth); 39 Insufficient (35 core, 4 breadth).
Conditionals: 51 supported with stated scope, 30 with limits, 2 insufficient, 42 not demonstrated.
32 original candidates. Reported source split 27 NCI / 4 NHS / 3 MedlinePlus (wrong; sums to 34).

## Corrections applied

Source split corrected to 25 NCI / 4 NHS / 3 MedlinePlus; per-candidate source detail was already correct and is unchanged. The claim that no general-companion rule exists is replaced: the settled rule (substantive general official material may companion with demonstrated applicability and general-scope labels, never as cancer-specific evidence) was already established in review checks and batch planning. OD-02 is resolved under that rule; OD-03/OD-04 blanket questions are retired as settled, not re-asked. Full before/after record: [CORRECTIONS.md](./CORRECTIONS.md).

## Companion reconciliation (after)

Two shared general passages collected in one bounded pass over already-recorded NCI leads and saved separately with provenance: chemo side effects (997 bytes) and radiation side effects with body-area chart plus late-effects section (8,972 bytes). Each was read in full; both are substantive explanations, not navigation.

Per-cell applicability demonstrated from already-reviewed treatment evidence, never implied: 18 of 19 G-FX cells gain a chemo and/or radio companion with exact modality, setting, and area-row labels (liver has no systemic chemo or radio in its offered scope, so no companion); SUP-003 gains acute chemo/radio companions with the Hodgkin PDQ itself pointing at general effects for treatment-emergent symptoms. Chemo companions cover acute effects plus recovery notes; radiation companions add the late-effects paragraph; disease-specific acute-vs-late depth remains missing everywhere and still gates nothing by implication (surgery-only, topical-only, trial-only, and radioiodine settings correctly yield no companion).

Supportive care: the coping hub is navigation-only and signposting fails the practical standard even under the settled rule, so all 19 B04/B05 gaps stand as final outcomes with the unmet criterion named (practical disease-relevant supportive explanation). No new supportive collection was justified or performed.

Narrow acceptances preserved with explicit splits: RET-001 keeps its bladder coping candidates while general symptom management stays open; the same companion-vs-broader distinction is recorded for RET-007 (physical symptom management open), RET-014 (beyond-AML support open), and RET-006 (narrowed, thin beyond named effects). All 125 conditional dispositions preserved verbatim; the new companions create no cross-category change.

## Eligible texts and rights

34 eligible versions prepared (32 originals + 2 companions) in [eligible-texts](./eligible-texts), each with transform log, hash, and lineage in [ELIGIBLE-TEXT-MANIFEST.json](./ELIGIBLE-TEXT-MANIFEST.json). Transforms removed only image markup/lines, figure-tied captions/credits, and link URLs; visible clinical wording, headings, context, and qualifiers preserved. Flagged interpretations are logged, not buried: 8 separator spaces at removed-span sites, PDQ inline captions retained as NCI text, one FNA caption removed with its figure (modality still covered in retained bullets), NHS charity text kept with URLs dropped.

Rights assessed per exact version against current official terms (NCI/PDQ and NHS previously checked 2026-11-21; MedlinePlus checked 2026-11-22): see [RIGHTS-APPROVAL-PACKET.md](./RIGHTS-APPROVAL-PACKET.md). No permissions granted; every approval field Pending; no holds needed and none hidden.

## Owner decisions

One consolidated request (D1): approve the 34 eligible hashes with limits, labels, attribution, and gate conditions, in whole or per hash. No separate rights exceptions, contradictions, extra collection, or launch-scope trade-offs exist. Batch 01 is untouched.

## Publication states

Content suitability, review completion, rights readiness, corpus promotion, and launch readiness remain distinct. Nothing here advances import or publication. Preservation proof: [PRESERVATION.json](./PRESERVATION.json).

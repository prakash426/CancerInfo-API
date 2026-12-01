# Corrections: exact before/after changes

Date: 2026-11-22. Original reports are preserved untouched for audit; all changes below live only in new reconciliation artifacts.

## 1. Source split 27/4/3 → 25/4/3

Before: [OWNER-DECISIONS.md](../OWNER-DECISIONS.md) line 26 (OD-01 recommendation) states NCI patient/PDQ text covers 27 files, with 4 NHS and 3 MedlinePlus. That sums to 34, not the 32 candidates on record.
After: the split is 25 NCI (8 standard pages + 17 PDQ excerpts), 4 NHS, 3 MedlinePlus = 32.
Evidence: per-candidate `source_family` detail in B02/B03/B04/B07 EVIDENCE.json files already sums to 25/4/3 and is unchanged; the reconciled [LEDGER.json](./LEDGER.json) counts carry the corrected split. Affected IDs: none (counts only; no candidate, verdict, or hash changed).

## 2. General-companion rule: claimed absent → applied as settled

Before: B06 RESULTS.md pattern section and closing line, OD-03 recommendation, OD-04 framing, and the B07 SUP-003 next-action framing each state that no general-companion rule exists or that one would need a new owner decision.
After: the rule was already settled (labeled narrow companions with demonstrated applicability recorded across QUILL review checks 1–7; shared official material companions only with demonstrated applicability, never as cancer-specific evidence). Navigation, signposting, trial pointers, and merely naming a problem still fail the practical standard under that same rule.
Evidence: settled decision text plus per-cell applicability records in the reconciled ledger. Affected IDs: OD-02 (SUP-003), OD-03 (19 G-FX requests), OD-04 (19 supportive requests). No accepted verdict was changed to make this correction.

## 3. OD-02/OD-03/OD-04 dispositions

Before: OD-02 offered three options including narrowing scope; OD-03/OD-04 asked the owner to decide the companion rule itself.
After: OD-02 resolved under the settled rule (general acute chemo/radio companions accepted with Hodgkin applicability demonstrated; Hodgkin-specific acute depth still missing). OD-03/OD-04 blanket questions retired as already settled; per-cell outcomes recorded (19 G-FX cells with companions except liver; 19 supportive cells without adequate companions as final gap outcomes).

## 4. Narrow acceptance vs broader coverage split

Before: B04 Suitable verdicts carried broader-depth caveats inside limit text, which could read as closing the whole cell (notably RET-001 general symptom management).
After: reconciled ledger separates companion suitability (preserved acceptances, nothing revoked) from broader-gap states: RET-001 general symptom management open; RET-007 physical symptom management open; RET-014 beyond-AML support open; RET-006 narrowed. Affected IDs: RET-001, RET-006, RET-007, RET-014.

## 5. New artifacts (additive only)

Two shared companion passages saved separately with provenance and hashes; 34 eligible versions with transform logs (see [ELIGIBLE-TEXT-MANIFEST.json](./ELIGIBLE-TEXT-MANIFEST.json)); reconciled ledger, rights packet, and preservation record. No original file was replaced and no approved hash changed; proof in [PRESERVATION.json](./PRESERVATION.json).

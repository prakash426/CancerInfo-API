# B05 results: G-SUP-B supportive breadth (3 requests)

Date: 2026-11-22. Retrieval session timestamp (UTC): 2026-11-22T06:39:08Z.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, remaining-work queue, QUILL decisions file, retained passage index, routing matrix, 200-item review, batch-01 approval packet and publication gates. All five queue source-input hashes re-verified OK at write time; no scope drift.
Scope: one bounded pass over the named routes per request plus already-approved source alternatives (NCI patient/PDQ, MedlinePlus own summaries, NHS, Te Aho). Practical supportive-care standard throughout: usable explanation of disease-specific support needs, not navigation, team-referral pointers, or trial pointers. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

3 requests Insufficient with precise next actions. Zero candidates saved. No Unresolved dispositions remain.

Pattern across the sweep: the shared NCI coping hub is a general link directory and cannot close any disease-specific cell; the NCI stomach coping page is byte-stable against all five retained passages (closed checks, nothing re-saved); both NCI treatment PDQs repeat the generic 2-paragraph follow-up pointer boilerplate; NHS has no support subpage for any of the three cancers (stomach 404s; NMSC and thyroid help URLs redirect to overviews carrying only the five standard subpages) and the three NHS treatment pages add only modality text plus pointers beyond the retained advanced passages; all three MedlinePlus own summaries lack any supportive subsection and their Living With sections are external link directories outside own-summary scope; Te Aho stomach and thyroid pages carry no supportive sections and Te Aho has no skin/NMSC page (melanoma-cancer is a distinct entity and was not used).

### SUP-016, C15-R07, NMSC disease-specific support

Result: Insufficient, no candidates. The accepted general palliative passage stands with its explicit general-only label; no disease-specific NMSC support text was found. NCI coping hub is general-only (shared with SUP-022); NCI skin treatment PDQ follow-up (Updated May 1, 2025) is generic pointer boilerplate matching retained P-b6d090659564a8c3e1b2-35; NHS has no NMSC support subpage and its treatment page (reviewed 16 September 2026) adds only a check-up pointer beyond modality text; MedlinePlus skin summary (updated August 9, 2025) has no supportive subsection; no Te Aho skin page exists.
Next action: re-retrieve if NCI publishes skin coping content or NHS adds an NMSC support page; any general coping use needs an explicit general-to-supportive equivalence decision first.

### SUP-020, C22-R07, stomach support beyond advanced context

Result: Insufficient, no candidates. Advanced UK acceptance plus coping companions stand. The entire NCI stomach coping page (Updated May 31, 2023, unchanged) matches the five retained passages P-d241a8b23d3868b01669-1 through -5 section by section (verified by normalized comparison; observed diffs are converter artifacts only: page header, image caption, promo-box title prefixes); these are closed checks and nothing was re-saved. NCI stomach treatment follow-up (Updated April 10, 2025) is thin test-monitoring text; NHS has no stomach support subpage (both URLs 404) and its treatment page (reviewed 20 August 2026) offers only team-referral pointers on diet and recovery beyond the retained advanced passage; MedlinePlus stomach summary (updated October 29, 2026) has no supportive subsection; Te Aho stomach has no supportive section.
Next action: re-retrieve if NCI publishes new stomach support content beyond the retained coping page or NHS adds a stomach support page; re-presenting retained coping sections -3 through -5 as new evidence is closed and needs an explicit equivalence decision first, and they add no general physical management in any case.

### SUP-022, C23-R07, thyroid support beyond advanced context

Result: Insufficient, no candidates. Advanced UK acceptance stands. NCI coping hub is general-only (shared with SUP-016); NCI thyroid treatment PDQ (Updated February 12, 2025) follow-up is generic pointer boilerplate matching retained P-145394186a7f8cdbacc0-25, and its palliative mentions sit inside advanced-disease treatment lists (excluded per precedent); no NCI thyroid coping page exists (404); NHS has no thyroid support subpage (redirect to overview) and its treatment page (reviewed 14 October 2026) adds only modality text beyond the retained advanced passage; MedlinePlus thyroid summary (updated November 3, 2023) has no supportive subsection; Te Aho thyroid has no supportive section; childhood thyroid passages stay excluded by the age boundary.
Next action: re-retrieve if NCI publishes thyroid coping content or NHS adds a thyroid support page.

## Rights uncertainties

Zero candidates saved, so no rights decision was needed and none was made. No permission was inferred for any text.
Route notes observed and preserved without saving text: NCI footer reuse notice on the stomach coping page (reproduce only per Reuse of NCI Information guidance; permitted digital reproduction credits NCI and links the original title); NHS review dates recorded per page above; MedlinePlus summaries carry NIH/NCI attribution lines with external link-directory sections excluded as non-own content; Te Aho pages read in context with no supportive sections found. WHO/NHS/source restrictions preserved; no WHO material was touched and the SUP-002 WHO noncommercial-only exclusion is untouched.

## Fidelity notes

No passages were saved, so there are no passage hashes to verify. Availability claims rest on live fetches in this session: HTTP 200 pages were converted to processed text and read in full (sections enumerated in the evidence JSON); 404 and redirect outcomes were recorded from final effective URLs. The stomach coping page stability check compared current converted text against all five retained passages with link-markup, caption, and promo-prefix normalization; substantive bodies match. No source-text errors were observed inside reviewed sections. No retained, accepted, or planning text was edited.

## Remaining gaps and next decisions

Three cells stay Insufficient for lack of practical disease-specific supportive text beyond already-accepted material in every approved source checked; each carries a precise next action above, all gated on future source publication or page revision rather than broader searching. No general-context, childhood, benign, metastatic, trial-pointer, treatment-list, or link-directory material was used to close any cell, and no narrow passage was silently widened.
Preserved untouched: the 128 original accepted reviews, 29 confirmed replacements, 8 archive checks, 5 primary switches, all companions/limits, batch-01 owner-approved candidates, both publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), G-FX side-effect boundaries for B06, melanoma/NMSC and differentiated/medullary/anaplastic boundaries, planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. No other batch IDs were processed. Batch-01's four eligible candidates were not reopened.

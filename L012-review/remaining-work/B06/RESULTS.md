# B06 results: G-FX-CORE core side effects (19 requests)

Date: 2026-11-22. Retrieval session timestamp (UTC): 2026-11-22T06:48:36Z.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, remaining-work queue, QUILL decisions file, retained passage index, routing matrix, 200-item review, batch-01 approval packet and publication gates. All five queue source-input hashes re-verified unchanged before retrieval.
Scope: one bounded pass over the named routes per request plus already-approved source alternatives (NCI patient/PDQ, MedlinePlus own summaries, NHS, Te Aho). Substantive adult disease-matched standard throughout. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

19 requests Insufficient with precise next actions. Zero candidates saved; the passages directory is intentionally empty. No Unresolved dispositions remain; every ID has a verdict.

Pattern across the sweep, verified on 79 live page fetches (plus 9 route probes): every NCI disease treatment page and adult patient PDQ carries the same pointer boilerplate ("Treatment for X may cause side effects. For information about side effects caused by treatment for cancer, visit our Side Effects page") with modality-link pointers and no disease-specific effects; the NCI side-effects hub is a general link directory; NCI chemo and radiation side-effect pages are substantive but general across all cancers with no agreed general-companion rule for side effects; all 19 reachable NHS treatment pages use the same signposting template with modality descriptions naming no effects and no Side Effects section; all verified MedlinePlus own summaries lack any side-effect content (the only two hits are external ACS/Lung Association links, excluded as non-own); all 13 verified Te Aho disease pages name modalities without effects. Five thin near-misses were read in full context and excluded as too thin (oesophageal narrowing sentence, ovarian fertility note, penile surgery-appearance note, cervical fertility/late-effects pointers, lip-oral planning mention).

### RET-002, C01-R08, bladder effects

Result: Insufficient, no candidates. NCI treatment page pointer-only (Updated Sep 2024); NHS template (reviewed Apr 2025); MedlinePlus and Te Aho carry no side-effect content; childhood lead excluded by boundary.
Next action: re-retrieve if NCI publishes disease-specific adult side-effect text or NHS substantively revises its treatment page; any general-modality use needs an explicit general-to-disease equivalence decision first.

### RET-005, C02-R08, brain effects

Result: Insufficient, no candidates. Adult brain PDQ pointer boilerplate (Updated Oct 2026; seizure/fluid supportive paragraph is G-SUP-adjacent, not effects); NHS route resolved through the correct malignant-brain-tumour treatment page (template); MedlinePlus and Te Aho none; three childhood leads excluded. Malignant-primary scope preserved.
Next action: as RET-002.

### RET-008, C04-R08, cervical effects

Result: Insufficient, no candidates. NCI cervical page pointer-only (Updated Apr 2025; fertility pointer and late-effects monitoring note too thin); NHS template; MedlinePlus and Te Aho none (sole Te Aho "effect" hit is vaccine effectiveness); childhood lead excluded.
Next action: as RET-002.

### RET-010, C05-R08, colorectal effects

Result: Insufficient, no candidates. Colon and rectal PDQs pointer boilerplate; NHS bowel template; MedlinePlus and Te Aho none; childhood lead excluded. Anal entity kept distinct.
Next action: as RET-002.

### RET-013, C07-R08, kidney effects

Result: Insufficient, no candidates. Renal-cell PDQ pointer boilerplate; NHS template; MedlinePlus and Te Aho none; Wilms and childhood-kidney leads excluded.
Next action: as RET-002.

### RET-016, C09-R08, lip oral effects

Result: Insufficient, no candidates. Lip-oral PDQ has no side-effects section at all (planning mention plus specialist referral only); NHS mouth template; MedlinePlus none; no Te Aho head-and-neck page (slug probed, 404). Pharynx and salivary exclusions preserved.
Next action: as RET-002.

### RET-018, C10-R08, liver effects

Result: Insufficient, no candidates. NCI liver treatment page (PDQ URL redirects) pointer-only; NHS template; MedlinePlus and Te Aho none. HCC and bile-duct scope kept distinct.
Next action: as RET-002.

### RET-020, C11-R08, lung effects

Result: Insufficient, no candidates. NSCLC and SCLC PDQs pointer boilerplate; NHS template; MedlinePlus none (sole hit is an external Lung Association link); Te Aho none; two childhood leads excluded. NSCLC/SCLC distinction preserved.
Next action: as RET-002.

### RET-022, C12-R08, melanoma effects

Result: Insufficient, no candidates. Melanoma PDQ pointer boilerplate; NHS template; MedlinePlus and Te Aho none; childhood lead excluded. Cutaneous scope preserved.
Next action: as RET-002.

### RET-024, C13-R08, mesothelioma effects

Result: Insufficient, no candidates. NCI meso page pointer-only; NHS route resolved through the correct treatment-for-mesothelioma page (template); MedlinePlus none; no Te Aho page (slug probed, 404); childhood lead excluded. Multi-site scope kept honest.
Next action: as RET-002.

### RET-026, C15-R08, NMSC effects

Result: Insufficient, no candidates. Skin PDQ pointer boilerplate; NHS NMSC template; MedlinePlus none; no Te Aho page (slug probed, 404).
Next action: as RET-002.

### RET-028, C16-R08, oesophageal effects

Result: Insufficient, no candidates. NCI side-effects section pointer-only (single narrowing/feeding-tube mention too thin against the brief-list precedent); NHS template; MedlinePlus none; Te Aho modality naming only; screening lead refused as wrong topic; childhood lead excluded.
Next action: as RET-002.

### RET-030, C17-R08, ovarian effects

Result: Insufficient, no candidates. Epithelial and germ-cell PDQs pointer boilerplate; NHS template with a two-sentence fertility note too thin (no modality label, source typo "you are not be able" noted); MedlinePlus and Te Aho none; childhood lead excluded. Epithelial boundary preserved.
Next action: as RET-002.

### RET-034, C19-R08, penile effects

Result: Insufficient, no candidates. NCI penile page pointer-only; NHS penile page has zero side-effect mentions (surgery-appearance note too thin); no MedlinePlus or Te Aho routes (slugs probed, 404). Epithelial scope preserved.
Next action: as RET-002.

### RET-037, C21-R08, salivary effects

Result: Insufficient, no candidates. Adult salivary PDQ pointer boilerplate; MedlinePlus one-sentence treatment summary; no NHS or Te Aho routes (slugs probed, 404); childhood lead excluded. Major-gland scope preserved.
Next action: as RET-002.

### RET-038, C22-R08, stomach effects

Result: Insufficient, no candidates. NCI stomach treatment page (PDQ URL redirects) pointer-only; NHS template; MedlinePlus none (sole hit is an external ACS link); Te Aho none; childhood lead excluded.
Next action: as RET-002.

### RET-039, C23-R08, thyroid effects

Result: Insufficient, no candidates. Thyroid PDQ pointer boilerplate; NHS template (radioiodine description names no effects); MedlinePlus and Te Aho none; childhood lead excluded. Subtype boundaries kept.
Next action: as RET-002.

### RET-041, C24-R08, uterine effects

Result: Insufficient, no candidates. Endometrial and sarcoma NCI pages pointer boilerplate; NHS womb template (aftercare section is follow-up signposting); MedlinePlus and Te Aho none; screening lead refused as wrong topic. Endometrial/sarcoma distinction preserved.
Next action: as RET-002.

### RET-043, C25-R08, vaginal effects

Result: Insufficient, no candidates. NCI vaginal treatment page (PDQ URL redirects) pointer-only; NHS vaginal template (aftercare is follow-up signposting); MedlinePlus none; no Te Aho page (slug probed, 404). Primary-vaginal scope preserved.
Next action: as RET-002.

## Rights uncertainties

No candidates saved, so no rights decision attaches to any passage; there is no evidence to clear. NCI footer reuse notices observed on fetched pages (reuse per NCI guidance, credit NCI, link original title; syndication notes). NHS pages carry review dates under Crown copyright. MedlinePlus summaries carry NIH attribution. Te Aho pages read in context. No permission inferred for any text; exact-use and publication permission remain separate gates. No WHO material touched.

## Fidelity notes

All pages read in full via processed-text conversion with links retained; side-effect sections checked in context, not by grep alone. Two guessed NHS subpage URLs 404d and were replaced with correct routes before dispositioning; three requested PDQ URLs redirect to NCI treatment pages, reviewed as the live route with both URLs recorded. PyPI was unreachable so conversion used a stdlib-only script. No passages saved, so no post-hash edits were possible and hash verification is vacuous (zero files). No source-text errors observed except the ovarian NHS fertility typo noted above, recorded as an observation, not evidence.

## Remaining gaps and next decisions

All 19 cells stay Insufficient for lack of substantive disease-specific adult side-effect text in any approved source checked; each carries a precise next action above, all gated on future source publication or page revision rather than broader searching, plus one open owner decision (whether general modality text may ever companion a disease cell, currently not agreed). No childhood, benign, metastatic, screening-scope, trial-pointer, or general-context material was used to close any cell.
Preserved untouched: the 128 original accepted reviews, 29 confirmed replacements, 8 archive checks, 5 primary switches, all companions/limits including the six accepted side-effect rows, batch-01 owner-approved candidates, both publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. No other batch IDs were processed.

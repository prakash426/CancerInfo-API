# B04 results: G-SUP-CORE supportive-care core gaps (20 requests)

Date: 2026-11-22. Retrieval session timestamp (UTC): 2026-11-22T06:29:42Z.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, remaining-work queue, QUILL decisions file, retained passage index, routing matrix, 200-item review, batch-01 approval packet and publication gates.
Scope: one bounded pass over the named routes per request plus already-approved source alternatives (NCI patient/PDQ, MedlinePlus own summaries, NHS, Te Aho). Practical supportive-care standard throughout. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

4 requests Suitable with exact limits (5 candidates saved). 16 requests Insufficient with precise next actions. No request needed a second pass beyond the planned alternative sweep; no Unresolved dispositions remain.

Pattern across the sweep: all 16 reachable NHS help-and-support pages use the same signposting template (specialist-team paragraph plus charity blocks) and carry no practical text; 5 NHS cancers have no support subpage at all (bowel, mouth, lung, liver, kidney redirect or 404); NCI treatment PDQs repeat a generic 2-paragraph follow-up pointer (the adult AML supportive-care section is the sole substantive exception); all 16 verified MedlinePlus own summaries lack any supportive subsection and their Living With sections are external link directories outside own-summary scope; Te Aho disease pages carry no supportive sections.

### RET-001, C01-R07, bladder supportive care

Result: Suitable with exact limits, two candidates (narrow coping companions; day-to-day symptom management still thin, recorded as a limit).
Candidate 1: [follow-up stress passage](./passages/RET-001-C01-bladder-NCI-followup-stress.txt), SHA-256 `c0e2162ec93c1eb6447da140e7f62d226e3ecb46a392a22adc95ed3ce36ad43a` (1,099 bytes). Source: NCI Coping with Bladder Cancer. Publisher date on page: Updated April 27, 2023. Recurrence-driven follow-up burden, three concrete stressors, directed coping next steps including fear-of-recurrence coping.
Candidate 2: [cost passage](./passages/RET-001-C02-bladder-NCI-cost.txt), SHA-256 `87b5b20500543313191fdb306dd986b038915c3aabb854ce2dd2ab6e3f1530eb` (771 bytes). Same page and date. Financial-toxicity explanation with coping resources, US cost context.
Exact limits: both are narrow coping companions with living-with-cancer category equivalence recorded; recorded urostomy and self-image companions keep their limits; incontinence routines and catheter-care steps still not demonstrated beyond post-surgical adjustment.
Leads: NCI coping page fetched and used (intro re-confirmed thin; recorded companions matched, not re-saved); NHS page fetched on retry and confirmed signposting; MedlinePlus and Te Aho bladder pages fetched with no supportive content.

### RET-006, C03-R07, breast supportive care

Result: Suitable with exact limits, one candidate (survivorship, follow-up, and coping context).
Candidate: [coping and follow-up passage](./passages/RET-006-C01-breast-NCI-coping-followup.txt), SHA-256 `2caa736b3c38d1c2aa0c6f755a01473cf6866b0e17b2cd6f413aa731cd6908dd` (4,306 bytes). Source: NCI Living with Breast Cancer and Survivorship. Publisher date on page: Posted December 2, 2025. Treatment-coping framing (lymphedema and fertility named, emotional effects, body image/sexuality), follow-up care (survivorship care plan, six-item recurrence-check list, financial-support box), fear-of-recurrence explanation including scanxiety.
Exact limits: survivorship/follow-up/coping context; named effects carry pointers, not management guides; late-effects, getting-support, and caregiver sections read and excluded as pointer-thin; pregnancy page excluded as a distinct population; no sex-specific statistics stated and the reviewed female series stays female; iStock image excluded.
Leads: NCI survivorship page fetched and used; pregnancy page fetched and excluded (distinct population, thin coping); both NHS pages fetched on retry and confirmed signposting; MedlinePlus and Te Aho breast pages fetched with no usable supportive text.

### RET-007, C04-R07, cervical supportive care

Result: Suitable with exact limits, one candidate (post-treatment monitoring guidance).
Candidate: [follow-up passage](./passages/RET-007-C01-cervical-NCI-followup.txt), SHA-256 `0fce08cf81c7d9116c82892537e2365df6cc2ee863bb095f56c757543ddb51c3` (1,587 bytes). Source: NCI Cervical Cancer Treatment. Publisher date on page: Updated April 3, 2025. Seven recurrence signs to report, follow-up schedule, checkup contents including late-effects monitoring.
Exact limits: follow-up/recurrence-vigilance context with treatment-page to supportive category equivalence recorded; day-to-day symptom self-management still thin; narrow coping companions keep their limits; cervix scope only.
Leads: NCI coping page fetched and matched already-recorded material (closed check not repeated); NCI treatment page fetched as an approved alternative and used; NHS page fetched on retry and confirmed signposting; MedlinePlus and Te Aho cervical pages fetched with no usable supportive text.

### RET-009, C05-R07, colorectal supportive care

Result: Insufficient, no candidates. Colon and rectal PDQs are pointer-only (colostomy mentions are surgical context; stage-IV palliative items are a treatment list, excluded per precedent, anal entity kept distinct); NHS has no bowel support subpage; MedlinePlus own summary has no supportive subsection and its Living With links are external; Te Aho bowel has no supportive section.
Next action: re-retrieve if NCI adds a colorectal coping page or NHS adds bowel support content; any general coping/ostomy use needs an explicit general-to-supportive equivalence decision first.

### RET-011, C06-R07, Hodgkin supportive care

Result: Insufficient, no candidates. NHS signposting; adult Hodgkin PDQ follow-up is generic pointer boilerplate; MedlinePlus and Te Aho lymphoma carry no supportive text.
Next action: re-retrieve if NCI adds a Hodgkin coping page or NHS substantively revises its support page.

### RET-012, C07-R07, kidney supportive care

Result: Insufficient, no candidates. Named Wilms route excluded by the childhood boundary; renal-cell PDQ follow-up is pointer-only; no NHS kidney support subpage exists; NCI type page is a hub; MedlinePlus and Te Aho carry no supportive text.
Next action: re-retrieve if NCI adds a kidney coping page.

### RET-014, C08-R07, leukaemia supportive care

Result: Suitable with exact limits, one candidate (adult AML induction supportive care).
Candidate: [AML supportive passage](./passages/RET-014-C01-AML-NCI-supportive.txt), SHA-256 `902f0017e489f85f0954589050cc35e64be0bda1396fa0020d34abaf428a51c6` (1,885 bytes). Source: NCI Acute Myeloid Leukemia Treatment (PDQ), patient version. Publisher date on page: Updated May 16, 2025. Close monitoring, myelosuppression mechanism, transfusions, antibiotics/antifungals.
Exact limits: adult AML induction-phase scope only; ALL, CLL, CML, and childhood scopes outside; no blended claims; PDQ excerpt must not be labeled a complete PDQ summary.
Leads: adult AML PDQ fetched and used; adult ALL PDQ fetched with only a one-item supportive mention (too thin, no blended claims); both NHS pages fetched on retry and confirmed signposting; Te Aho leukemia fetched with no supportive section; childhood AML lead not fetched per the childhood boundary.

### RET-015, C09-R07, lip and oral cavity supportive care

Result: Insufficient, no candidates. Lip-oral PDQ pointer-only; no NHS mouth support page; MedlinePlus none; no Te Aho head-and-neck page. Pharynx/salivary exclusions preserved.
Next action: re-retrieve if NCI adds head-and-neck coping content or NHS adds mouth support content.

### RET-017, C10-R07, liver supportive care

Result: Insufficient, no candidates. No NHS liver support page; NCI liver treatment page pointer-only; MedlinePlus and Te Aho carry no supportive text. HCC/bile-duct scope kept distinct.
Next action: re-retrieve if NCI adds a liver coping page.

### RET-019, C11-R07, lung supportive care

Result: Insufficient, no candidates. Named childhood route excluded by boundary; NSCLC/SCLC PDQs pointer-only (NSCLC supportive pointers go to general PDQs, excluded); no NHS lung support page; MedlinePlus and Te Aho carry no supportive text. NSCLC/SCLC distinction preserved.
Next action: re-retrieve if NCI adds a lung coping page.

### RET-021, C12-R07, melanoma supportive care

Result: Insufficient, no candidates. NHS signposting; melanoma PDQ pointer-only; MedlinePlus and Te Aho carry no supportive text. Cutaneous scope preserved.
Next action: re-retrieve if NCI adds a melanoma coping page or NHS substantively revises its support page.

### RET-023, C13-R07, mesothelioma supportive care

Result: Insufficient, no candidates. NHS signposting; NCI mesothelioma page pointer-only; no MedlinePlus or Te Aho mesothelioma routes. Multi-site scope kept honest.
Next action: re-retrieve if NCI adds mesothelioma coping content.

### RET-025, C14-R07, NHL supportive care

Result: Insufficient, no candidates. NHS signposting; NHL PDQ pointer-only; no MedlinePlus NHL topic; Te Aho lymphoma is family-level with no supportive section.
Next action: re-retrieve if NCI adds NHL coping content.

### RET-027, C16-R07, oesophageal supportive care

Result: Insufficient, no candidates. NHS signposting (stale review date: reviewed 5 May 2020, due 5 May 2023); NCI oesophageal page pointer-only; MedlinePlus names nutritional support in one sentence without explanation; Te Aho none. SCC/adenocarcinoma labeling preserved.
Next action: re-retrieve if NCI adds oesophageal coping content or NHS revises its page.

### RET-029, C17-R07, ovarian supportive care

Result: Insufficient, no candidates. NHS signposting; ovarian-epithelial PDQ pointer-only; MedlinePlus and Te Aho carry no supportive text; the retained nine-record queue was inspected and resolved as no-evidence (eight charity blocks plus one childhood passage). Epithelial boundary preserved.
Next action: re-retrieve if NCI adds an ovarian coping page.

### RET-033, C19-R07, penile supportive care

Result: Insufficient, no candidates. NHS signposting; NCI penile page has no supportive explanation; no MedlinePlus or Te Aho penile routes.
Next action: re-retrieve if NCI adds penile coping content.

### RET-035, C20-R07, prostate supportive care

Result: Insufficient, no candidates. NHS signposting; prostate PDQ pointer-only; MedlinePlus none; Te Aho effects list names effects without management and is G-FX-adjacent, left untouched for B06.
Next action: re-retrieve if NCI adds prostate coping content.

### RET-036, C21-R07, salivary supportive care

Result: Insufficient, no candidates. Salivary PDQ pointer-only; MedlinePlus overview only; no Te Aho head-and-neck/salivary page; no NHS route. Major-gland scope preserved.
Next action: re-retrieve if NCI adds head-and-neck coping content.

### RET-040, C24-R07, uterine supportive care

Result: Insufficient, no candidates. Endometrial page pointer-only; NHS womb signposting; MedlinePlus and Te Aho carry no supportive text. Endometrial/sarcoma distinction preserved.
Next action: re-retrieve if NCI adds uterine coping content.

### RET-042, C25-R07, vaginal supportive care

Result: Insufficient, no candidates. NHS signposting; NCI vaginal page pointer-only; MedlinePlus none; no Te Aho vaginal page. Primary-vaginal scope preserved.
Next action: re-retrieve if NCI adds vaginal coping content.

## Rights uncertainties

All 5 candidates: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred.
NCI evidence observed: footer reuse notice on every used page (reuse per NCI guidance, credit NCI, link original title), syndication notes on coping/treatment pages, and PDQ permission terms on the AML page (text conditions; images permission-gated). No images sit in any saved passage.
NHS evidence observed (no passage saved): UK01 route pages carry review dates; no reuse grant recorded since no NHS text was saved.
MedlinePlus evidence observed (no passage saved): NLM-owned summaries with NIH attribution lines; link-directory sections excluded as non-own content.
Te Aho evidence observed (no passage saved): disease pages read in context; no supportive sections found, so footer terms were not dispositive for any candidate.
Plan route notes preserved for every candidate, including asset and third-party exclusions.

## Fidelity notes

Passages are saved exactly as retrieved in processed-text form, with dictionary and site link markup retained and no silent edits. Page chrome and out-of-locator sections were read in context and are listed as omissions in the evidence JSON. No truncation inside any locator. One converter fix preceded slicing (NCI summary-box heading on the breast page); no saved passage was edited after hashing, and all five hashes re-verify. Four guessed PDQ URLs 404d and were replaced with correct URLs before any slicing; eight NHS fetches timed out once and succeeded on retry. No source-text errors were observed inside the saved passages. The oesophageal NHS page carries a stale review date (due 5 May 2023), recorded as an observation, not evidence.

## Remaining gaps and next decisions

Four cells close with exact limits, pending the already separate gates (exact use rights, provenance and label enforcement, technical validation). Sixteen cells stay Insufficient for lack of practical disease-specific supportive text in any approved source checked; each carries a precise next action above, all gated on future source publication or page revision rather than broader searching. No general-context, childhood, benign, metastatic, trial-pointer, or treatment-list material was used to close any cell.
Preserved untouched: the 128 original accepted reviews, 29 confirmed replacements, 8 archive checks, 5 primary switches, all companions/limits, batch-01 owner-approved candidates, both publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), G-FX side-effect boundaries for B06, planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. No other batch IDs were processed.

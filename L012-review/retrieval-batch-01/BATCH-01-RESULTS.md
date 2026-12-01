# Batch 01 results: P1a first batch (RET-003, RET-031, RET-004, RET-032)

Date: 2026-11-21. Retrieval session timestamp (UTC): 2026-11-21T20:01:26Z.
Machine readable twin: [evidence JSON](./BATCH-01-EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, QUILL decisions file.
Scope: one bounded pass over the named routes per request. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

All four requests: Suitable with exact limits. No request needed a second pass.

### RET-003, C02-R04, adult primary malignant brain/CNS diagnosis

Result: Suitable with exact limits. Candidate [diagnosis passage](./passages/RET-003-C01-adult-brain-PDQ-diagnosis.txt), SHA-256 `db727304e1b6a41f46a881a07c81e813aae27f539f88ad530b9c1dcbffc22623` (13,581 bytes).
Source: NCI Adult Central Nervous System Tumors Treatment (PDQ), patient version. Publisher date on page: Updated October 14, 2026.
Why it passes: the passage walks history, physical/neurological/visual-field exams, tumor markers, gene testing, CT, MRI with gadolinium plus MRS, SPECT, PET, then stereotactic or open biopsy with pathology type/grade and tissue studies, plus the cannot-biopsy fallback.
Exact limits: brain and spinal cord coverage; germ cell marker note is subtype specific; benign-likely note is context only; no TNM staging per the source; images excluded from text use.
Leads: adult PDQ fetched and used. DIPG lead fetched and excluded as childhood scope (page titled Childhood DIPG; primarily ages 5 to 10; rare in adults). Childhood glioma lead not fetched per the childhood boundary.

### RET-031, C19-R04, adult penile cancer diagnosis

Result: Suitable with exact limits. Candidate [diagnosis passage](./passages/RET-031-C01-penile-NCI-diagnosis.txt), SHA-256 `faba2d4b49c44d9ff8c95aa7e6370b6096b6c2c0c6fae3d46ca27ff180f2c365` (1,112 bytes).
Source: NCI Penile Cancer Diagnosis and Prognosis. Publisher date on page: Updated May 16, 2025.
Why it passes: the passage walks history, physical exam, physical exam of the penis, then biopsy (incisional or excisional) with pathologist confirmation. It is not a second-opinion paragraph alone.
Exact limits: concise test list; no imaging named on the page; prognosis factors sit in a separate section; histology boundary preserved.
Leads: single NCI lead fetched and used.

### RET-004, C02-R06, adult primary malignant brain/CNS treatment

Result: Suitable with exact limits. Candidate [treatment overview passage](./passages/RET-004-C01-adult-brain-PDQ-treatment-overview.txt), SHA-256 `16e7908b955030301e8c0d9771e4a1572f627334994f777b24b1f4438fbb6266` (15,376 bytes).
Source: same NCI adult PDQ page as RET-003 (shared page, separate acceptance result). Publisher date on page: Updated October 14, 2026.
Why it passes: a general adult primary overview naming and explaining five treatment types (active surveillance, surgery, radiation, chemotherapy, targeted therapy) plus supportive care. Not metastatic scope, not benign scope, not boilerplate without types.
Exact limits: brain and spinal cord coverage; surveillance bounded to very slow-growing tumors without symptoms; bevacizumab note is recurrent glioblastoma specific; trial therapies investigational; metastatic and by-type sections outside the passage; subtype detail stays with retained companions; image and video references excluded from text use.
Leads: adult PDQ fetched and used. DIPG fetched and excluded as childhood scope. Four childhood PDQ leads not fetched per the childhood boundary.

### RET-032, C19-R06, adult penile cancer treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [NCI treatment passage](./passages/RET-032-C01-penile-NCI-treatment.txt), SHA-256 `61babbfaf1924566ec1d0a1d992041512061435fac538e3cdfe6ebb8758754eb` (5,914 bytes). Source: NCI Penile Cancer Treatment, Updated May 16, 2025. Covers surgery (Mohs, laser, cryosurgery, circumcision, wide local excision, penectomy, nodes, adjuvant), radiation (external/internal), chemotherapy (topical stage 0, systemic for large/nodal/spread disease), immunotherapy (topical imiquimod). Mohs image asset excluded from text use.
Candidate 2: [NHS treatment passage](./passages/RET-032-C02-penile-NHS-treatment.txt), SHA-256 `7f498980b41d161fe420538578ca75da2c503022b1d0cd5e76c86250477d64aa` (3,955 bytes). Source: NHS Treatment for penile cancer, page last reviewed 9 April 2024, next review due 9 April 2027. Covers early triage, surgery options with reconstruction note, creams, laser, cryotherapy, chemotherapy and radiotherapy settings. UK context; unchanged text; advanced/palliative section read and excluded; charity links retained verbatim but their targets not retrieved.
Exact limits: US versus UK jurisdiction kept; histology boundary preserved; retained palliative entries unchanged.
Leads: both named leads fetched and used.

## Rights uncertainties

All five candidates: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred.
NCI evidence observed: footer reuse notice (reuse per NCI guidance, credit NCI, link original title) and PDQ permission terms (text conditions; images permission-gated, including the Terese Winslow credited Mohs image).
NHS evidence observed: Crown copyright footer; no reuse grant on the page; unchanged-copy rights unchanged per decisions.
Plan route notes preserved for every candidate, including asset and third-party exclusions.

## Fidelity notes

Passages are saved exactly as retrieved in processed-text form, with dictionary and site link markup retained and no silent edits. Page chrome and out-of-locator sections were read in context and are listed as omissions in the evidence JSON. No truncation inside any locator. No source-text errors observed; NHS spellings preserved as published.

## Remaining gaps and next decisions

No blocking candidate gap remains for these four cells. The next specific decisions are the already separate gates: exact use rights, provenance and label enforcement, and technical validation. No broader searching is proposed.
Preserved untouched: 29 confirmed replacements, 8 archive checks, 5 primary switches, publication holds (C07-R05, C22-R03), pairing and conditional workstreams, all other RET and SUP requests, planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses.

## Correction note

2026-11-21: the RET-032-C02 SHA-256 recorded in the evidence JSON had a single-character transcription error (`5e76d862` for `5e76c862`). Recomputation from the untouched passage file produced `7f498980b41d161fe420538578ca75da2c503022b1d0cd5e76c86250477d64aa`, agreeing with the independently observed hash, and the JSON record was corrected. The hash printed in this results file was already correct. The passage file was not edited and its bytes are unchanged.

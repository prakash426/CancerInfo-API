# COND survival results: 25 conditional existing-evidence checks

Date: 2026-11-22. Worker: batch worker C-survival.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): fixed queue L012-REMAINING-WORK-QUEUE.json, batch plan JSON and MD, QUILL-L012-DECISIONS.md, retained passage index, routing matrix all-925-category-plan.json, L012-200-ITEM-RESULTS.md, batch-01 NCI-APPROVAL-PACKET.json and PUBLICATION-GATES.json.
Scope: one finite retained-evidence disposition pass over the 25 survival COND cells in the fixed queue. Every direct candidate full text read (8 passages across 5 cells); every shared general candidate full text read (2 passages). Population, stage, country, and date context retained per cell. Nothing retrieved, imported, promoted, or published. Outcomes below are evidence dispositions, not corpus promotion or publication approval.

## Outcome tally

4 Supported with stated scope. 1 Supported with limits. 0 Insufficient. 20 Not demonstrated. 0 Not applicable. Zero proposed additional retrieval requests: survival sits outside the agreed launch offer (conditional checks stay outside the batch plan; all 25 cells are NOT_STORED in both states), so every gap below is an honest permissible gap, not a launch blocker.

## Supported with stated scope (4)

### COND-bladder-cancer-survival

Disposition: Supported with stated scope.
Direct evidence read: P-8fdea5681acd82ce7407-2 (5-year relative survival by extent: 97% carcinoma in situ of the bladder alone, 71% localized, 39% regional, 8% metastatic; relative-survival definition with a localized worked example), -3 (statistics-are-population caveats: no individual prediction, varied treatments, lag for newer treatments; Updated April 27, 2023).
Stated scope and limits: US NCI jurisdiction; April 2023 page date; stage context retained including the in-situ figure, which stays labeled as in-situ scope per the queue annex allowance for bladder tumours. Adult/general profile as sourced. No individualized prediction; figures are source-stated population statistics.

### COND-cervical-cancer-survival

Disposition: Supported with stated scope.
Direct evidence read: P-a7f7edd98d3a67fc35e6-2 (5-year relative survival by extent: 91% early stage with worked example, 60% spread to nearby tissues/organs/regional nodes, 19% distant spread, 67% all people), -3 (statistics-are-population caveats; Updated April 27, 2023).
Stated scope and limits: US NCI jurisdiction; April 2023 page date; stage context retained. No individualized prediction; figures are source-stated population statistics.

### COND-pancreatic-cancer-survival

Disposition: Supported with stated scope.
Direct evidence read: P-5e45eab282e44b0352dd-3 (overall 5-year relative survival 13% with plain-language meaning; SEER 2015-2021 stage split: 44% localized, 17% regional, 3% distant; relative-survival definition).
Stated scope and limits: US NCI SEER statistics with an explicit 2015-2021 collection period; stage context retained. No page date in retained text (unknown stays unknown). The individual-prediction caveat is supplied only by the shared general passage and stays labeled as general context, not disease-specific evidence. No subtype split is claimed beyond what this text states. No individualized prediction.

### COND-stomach-cancer-survival

Disposition: Supported with stated scope.
Direct evidence read: P-a418942260e5cb9ef766-2 (overall 5-year relative survival 36% with worked example; stage split: 75% localized, 35% regional, 7% metastatic; relative-survival definition), -3 (statistics-are-population caveats; Updated May 31, 2023).
Stated scope and limits: US NCI jurisdiction; May 2023 page date; overall-plus-stage context retained. No individualized prediction; figures are source-stated population statistics.

## Supported with limits (1)

### COND-breast-cancer-survival

Disposition: Supported with limits.
Direct evidence read: P-5bf3fb2dbbfda33cd031-3 (female SEER 2016-2022: 91.9% all types combined; stage split 100.0% localized / 87.5% regional / 33.8% distant; HR/HER2 subtype splits 95.8% HR+/HER2- / 92.2% HR+/HER2+ / 87.0% HR-/HER2+ / 78.7% triple-negative, each with its own stage split; relative-survival definition).
Limits: female-only statistics; no male or childhood breast survival passage exists in the direct set, so male and childhood applicability is undemonstrated and the female series is never applied to all breast cancer per the queue boundary. The individual-prediction caveat is supplied only by the shared general passage and stays labeled as general context. US NCI SEER jurisdiction with an explicit 2016-2022 period; no page date in retained text. Exact missing scope: male and childhood breast survival figures (named; not a launch item).

## Not demonstrated (20)

Every cell below has zero direct candidates. The 2 shared general passages were each read in full (P-6030010628f3e7bc6020-4: survival-statistic types including cancer-specific, relative, overall, and disease-free survival, with the population-statistics caveat; P-54b847c48d332847857f-15: screening-bias effects on apparent survival time including lead-time bias, overdiagnosis, and healthy screenee bias) and both are flagged General context only. Per the queue routing action, disease-specific answers stay unavailable on general text alone, and no absence-of-survival-content claim is inferred from a missing page. No cell below is marked Not applicable: that disposition needs an evidence-backed rationale, and no evidence here states anything about the named cancer. General text was never silently promoted to cancer-specific coverage.

### COND-brain-cns-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: malignant primary adult CNS survival rates by type/grade; benign-tumour and childhood-subtype contexts stay separate per the queue boundary, and no TNM schema is forced.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-colorectal-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: colon and rectal survival rates as distinct routes; anal cancer excluded per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-hodgkin-lymphoma-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: adult Hodgkin survival rates with subtype, stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-kidney-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: kidney survival rates; renal pelvis/ureter stay excluded and childhood Wilms material stays separately labeled per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-leukaemia-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: subtype-split survival rates (ALL, AML, CLL, CML, hairy cell) with adult/child pages kept separate; no universal stage I-IV schema claimed. No subtype claim made.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-lip-oral-cavity-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: lip/oral-cavity survival rates with site, stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-liver-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: liver survival rates with the liver and bile-duct routes kept separate; extrahepatic bile-duct material stays excluded per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-lung-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: NSCLC, SCLC, and childhood-histology survival rates kept separate; no blended lung claim.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-melanoma-of-skin-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: cutaneous melanoma survival rates; ocular and mucosal out of scope per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-mesothelioma-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: mesothelioma survival rates with site, stage, age, and jurisdiction labels; multi-site scope kept honest by keeping the cell empty.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-non-hodgkin-lymphoma-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: adult and childhood NHL survival rates with subtype scope retained; the GCO statistical-classification conflict is untouched. No subtype claim made.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-non-melanoma-skin-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: NMSC survival rates; precancer is not invasive cancer and the BCC/GCO incidence note is preserved per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-oesophageal-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: oesophageal survival rates with histology, stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-ovarian-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: ovarian (C56) survival rates; fallopian-tube/primary-peritoneal sections, germ-cell/childhood contexts, and borderline tumours stay separate per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-penile-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only. Batch-01 penile diagnosis/treatment candidates untouched and not reopened.
Exact missing scope: penile survival rates with stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-prostate-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: prostate survival rates with stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-salivary-gland-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: major salivary-gland survival rates for direct C07-C08 statistical alignment; minor-gland scope stays labeled per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-thyroid-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: thyroid survival rates with subtype, stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-uterine-corpus-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: endometrial and uterine-sarcoma survival rates as distinct routes; no endometrial passage represents all C54 disease per the queue boundary.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-vaginal-cancer-survival

Disposition: Not demonstrated. No direct candidates. General passages only.
Exact missing scope: vaginal survival rates with stage, age, and jurisdiction labels.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

## Cross-references to authorized batch evidence

None used. No authorized batch retrieved survival-scope text: batch-01 covers brain/penile diagnosis and treatment only; B02 covers diagnosis/treatment breadth; B03 covers risk breadth; B04/B05 cover supportive care; B06/B07 cover side effects. All 58 remaining requests are supportive care, side effects, treatment, diagnosis, or risk topics; none is a survival topic. No overlap exists between any survival COND cell and any authorized retrieval request, so every disposition above rests on retained evidence alone.

## Proposed additional requests

None. Survival categories are conditional checks outside the retrieval batch plan (plan: conditionals stay outside; decisions: one finite disposition pass, no automatic retrievals), and the core L012 categories do not include survival, so no survival gap affects the agreed launch offer. The 20 open cells (each with exact missing scope named above) and the one narrowed cell (breast, male/childhood figures named) are documented as honest permissible gaps. All 25 cells are NOT_STORED in both states, which removes any stored-content risk.

## Rights uncertainties

All dispositions: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred. All 10 retained passages are NCI text candidates (US01 patient information, US02 PDQ) with component review required, per queue route notes. Syndication footers observed inside NCI texts (bladder, cervical) are noted, not treated as grants.

## Fidelity notes

All 8 direct and 2 general passage bodies read in full from the retained index, not from headings. Fixed-queue input hashes re-verified unchanged for all five recorded inputs (batch plan JSON, routing matrix, decisions file, retained index, publication gates). No other batch IDs processed: same-document segments tagged to other categories were never read for content or used. Population, stage, country, and date context retained per cell: US NCI jurisdiction throughout; dated passages preserved as published (bladder and cervical April 2023, stomach May 2023, breast SEER 2016-2022, pancreatic SEER 2015-2021); undated passages keep unknown dates unknown. No individualized medical advice is given or implied anywhere above; survival figures are source-stated population facts with population, stage, country, and date labels. Shared passages support only the cells where applicability was separately demonstrated; general passages were never promoted to disease-specific coverage.

## Preserved untouched

128 original accepted reviews, 29 confirmed replacements, 8 archive checks, 5 primary switches, all companions and limits, batch-01 owner-approved candidates, both publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. Batch-01's four eligible candidates were not reopened. NHS stays optional and no NHS passage was needed here.

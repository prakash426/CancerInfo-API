# COND screening results: 25 conditional existing-evidence checks

Date: 2026-11-22. Worker: batch worker C-screening.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): fixed queue L012-REMAINING-WORK-QUEUE.json, batch plan JSON and MD, QUILL-L012-DECISIONS.md, retained passage index, routing matrix all-925-category-plan.json, L012-200-ITEM-RESULTS.md, batch-01 NCI-APPROVAL-PACKET.json and PUBLICATION-GATES.json.
Scope: one finite retained-evidence disposition pass over the 25 screening COND cells in the fixed queue. Every direct candidate full text read (127 passages); every shared general candidate full text read (23 passages). Nothing retrieved, imported, promoted, or published. Outcomes below are evidence dispositions, not corpus promotion or publication approval.

## Outcome tally

11 Supported with stated scope. 3 Supported with limits. 2 Insufficient. 9 Not demonstrated. 0 Not applicable. Zero proposed additional retrieval requests: screening sits outside the agreed launch offer (conditional checks stay outside the batch plan; 21 of 25 cells are NOT_STORED in both states; the 4 stored or pending cells are all Supported), so every gap below is an honest permissible gap, not a launch blocker.

## Supported with stated scope (11)

### COND-breast-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-88de59936f5ee49caa5f-3 (male: screening mammograms not usually recommended, clinical breast exams), P-0d8e1c5d50f11fc57409-1 (screening finds cancer earlier; reduces deaths; routine care for women), P-0d8e1c5d50f11fc57409-8 (benefits and harms: false positives, overdiagnosis, delayed diagnosis, radiation; Updated December 2, 2025), P-0731820a91cc4771e01c-1 and -2 (research context: mammography effective test, TMIST, risk-based screening, DCIS overdiagnosis), P-49f93adc5b87bb7e869d-5 (NZ: free biennial mammogram for eligible females 45-69), P-547a038b49e0cad6c0ee-1 (Spain, retained in Spanish: programme goal is earliest diagnosis to cut mortality).
Stated scope and limits: female routine screening focus; male passage is a separately labeled companion (no routine male mammograms); NZ and ES passages are jurisdiction-specific and ES is Spanish-language; research passages are research context, not established-practice claims. Screening kept distinct from diagnosis: no diagnostic-workup passage is used to carry screening coverage.

### COND-cervical-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-db13dff0d171c44f77e2-7 (HPV and Pap tests find infections and precancers; regular screening from the 20s), P-bd55a4e149cc84994de0-1 through -10 (full NCI screening page: goal, three test types, USPSTF/ACS age schedules 21-29 / 30-65 / 65+, exceptions including HIV, immunosuppression, DES, hysterectomy cases, where to get screened, what to expect, risks; Updated February 13, 2025), P-b0c9db9b1b8cad7da097-1 through -3 (next steps after abnormal results: HPV result meaning, Pap result taxonomy including ASC-US through cancer cells), P-fa4a41c2cfc692cebb16-5 (WHO global: high-performance test every 5-10 years from 30, HIV-positive every 3-5 years from 25, screen-and-treat options), P-2c04bacdd2e17dbbe0f6-1 (Spain, retained in Spanish: programme goal is cutting incidence and mortality via precursor detection).
Stated scope and limits: US guideline ages are US jurisdiction; WHO schedule is global guidance; ES passage is Spain-scoped and Spanish-language; abnormal-result passages are post-screening follow-up and stay inside the screening boundary (no treatment-coverage claim). Screening kept distinct from diagnosis: colposcopy and biopsy appear only as follow-up of screening, not as a diagnostic-pathway claim.

### COND-colorectal-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-9a77a2ffbde6d15847c7-1 and -11 through -19 (PDQ: what screening is, DRE shown ineffective, trial pointer, risks including colonoscopy, sigmoidoscopy, virtual colonoscopy, stool-test harms), P-9ba1f14e35a57382d66e-3 through -9 (fact sheet: guidelines from 45 to 75 with 76-85 individualized, stool/visualization/blood methods with intervals, choosing a test, US insurance coverage, abnormal-result follow-up, research tests; Reviewed October 29, 2024), P-c79ca0617323320b4725-5 (MedlinePlus: screening from 45 to at least 75, test types, provider discussion), P-dab964d6445ac0636c3e-1 (Spain, retained in Spanish: early-diagnosis programme goal).
Stated scope and limits: US guideline ages and insurance passage are US jurisdiction; ES passage is Spain-scoped and Spanish-language; anal cancer excluded from colorectal scope per the queue boundary; DRE is evidence of ineffectiveness, not a usable test; blood-based tests are not in first-line guidelines; research passages are research-only. Screening kept distinct from diagnosis: follow-up colonoscopy after a positive screen is stated as a diagnostic exam, not screening itself.

### COND-lip-oral-cavity-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-b5d70769da2edad329fc-1 (what screening is), -6 (no standard or routine screening tests; no mortality benefit shown; routine dental/medical check description with leukoplakia/erythroplakia watch; lesion workup procedures: toluidine blue, fluorescence, exfoliative cytology, brush biopsy; EBV testing studied for nasopharyngeal cancer), -7 (trials pointer), -8 through -11 (risks: overdiagnosis, false negatives, false positives).
Stated scope and limits: the supported claim is the explicit no-standard-screening statement plus the routine-check description; nasopharyngeal and EBV sections sit outside the lip/oral-cavity cell and must stay labeled as such; lesion workup procedures are conditional on a seen lesion, not a screening programme.

### COND-lung-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-b94fb0248480a5050fbb-1 (what screening is), -6 (three studied tests: LDCT, chest x-ray, sputum cytology), -7 (annual LDCT cut lung-cancer deaths in the National Lung Screening Trial: ages 55-74, 30 pack-years, current or quit within 15 years), -8 (chest x-ray and/or sputum cytology do not cut deaths), -9 (trials pointer), -10 through -15 (risks: overdiagnosis, false negatives, false positives with biopsy/collapse harms, radiation exposure, shared decision prompt).
Stated scope and limits: the mortality-benefit claim is bounded to the heavy-smoker trial population; no general-population screening claim; NSCLC/SCLC/childhood histologies stay separate per the queue boundary.

### COND-oesophageal-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-81b756211cdd3bdb466d-1 (no standard or routine screening test for esophageal cancer), -9 (screening tests studied in trials), -10 (risks: no proven mortality reduction, false negatives, false positives).
Stated scope and limits: the supported claim is the explicit no-standard-screening statement plus risks and trial status. Test-description detail sits in same-document segments tagged to another category (diagnostic_tests batch scope); named as a lead only, not processed here.

### COND-ovarian-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-63b60fabd1d106ec9ac7-1 (what screening is), -6 (pelvic exam not shown to cut deaths), -7 (TVU not shown to cut deaths), -8 (CA-125, alone or with TVU, not shown to cut deaths), -9 (trials pointer), -10 through -13 (risks: no benefit if advanced, false negatives, false positives with laparoscopy/laparotomy and unneeded oophorectomy harms).
Stated scope and limits: the supported claim is that studied tests have not been shown to reduce ovarian-cancer deaths, with full risk coverage; fallopian-tube and primary-peritoneal sections sit outside C56 ovarian scope and must stay labeled; germ-cell, childhood, and borderline contexts excluded per the queue boundary.

### COND-pancreatic-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-d65f04804db0e86bfbd9-1 (what screening is; no standard test yet), -2 (no standard tests; average-risk screening not recommended; increased-risk people should be screened), -3 (family-history criterion: two or more close relatives, genetic counseling), -4 (incidentally found lesions monitored, usually CT), -5 through -8 (tests for increased-risk people: CT most common, endoscopic ultrasound, MRI/MRCP), -9 (benefits and harms: earlier treatment benefit; false positives, overdiagnosis, false negatives), -10 (trials for increased-risk people; Posted August 3, 2026).
Stated scope and limits: increased-risk only; average-risk non-recommendation preserved; research context throughout (no established-practice claim); no individualized advice (family-history criterion is source-stated eligibility, not a personal recommendation).

### COND-prostate-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-9d19ce8e4babfe557b86-1 (what screening is), -6 (no standard or routine screening test), -7 (DRE description), -8 (PSA description; early detection mortality benefit unclear), -9 (PCA3 RNA test for selected post-biopsy patients), -10 (trials pointer), -11, -14, -15 (risks: false negatives, false positives), P-ee84148fcda7cc87adfb-2 (PSA not recommended for routine population screening; shared decision at 55-69; not recommended 70+; higher-risk groups from 40/45), -4 (elevated-PSA follow-up: repeat PSA, observation, MRI/micro-ultrasound, biopsy routes), -5 (quantified benefits and harms: small mortality reduction, overdiagnosis with urinary/bowel/sexual harms, false-positive rates, per-1000 USPSTF estimates).
Stated scope and limits: US guideline context; no routine population screening; shared-decision and age bounds preserved. Minor source-text caution: the PSA passage spells the task force "United States Preventive Serves Task Force"; content unaffected, no correction applied.

### COND-stomach-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-7fa88bfe33c87a5d00df-1 (no standard or routine screening tests in the United States for average-risk people; research ongoing), -4 (risks: false negatives, false positives, upper-endoscopy complications including puncture, bleeding, breathing and heart problems; Updated May 31, 2023).
Stated scope and limits: US average-risk scope; the supported claim is the explicit no-standard-screening statement plus risks. Same-document test-description segments are tagged to another category (diagnostic_tests batch scope); named as a lead only, not processed here.

### COND-thyroid-cancer-screening

Disposition: Supported with stated scope.
Direct evidence read: P-e0a67b31d04105a4c40c-1 (what screening is), -6 (no standard or routine screening test; incidental finding routes: neck check on exam, unrelated surgery, unrelated ultrasound), -7 (screening not shown to cut deaths; no US randomized trials; neck exam and ultrasound do not cut mortality risk), -8 (trials pointer), -9, -11, -12 (risks: general, false negatives, false positives with FNA follow-up).
Stated scope and limits: the supported claim is the explicit no-standard-screening statement plus the no-mortality-benefit evidence and risks; incidental detection is not a screening recommendation.

## Supported with limits (3)

### COND-melanoma-of-skin-screening

Disposition: Supported with limits.
Direct evidence read: P-5fe09a3d9875d22a2d90-1 (what screening is), -6 (self-exam plus clinical exam; skin exams not shown to cut deaths; prior-skin-cancer follow-up; biopsy path with second-pathologist option; melanoma-specific early-visibility paragraph; app-study note), -7 (trials pointer), -8 through -11 (risks: no guaranteed benefit, false negatives, false positives).
Limits: shared skin-site page (also serves the NMSC cell; separate applicability demonstrated here via the cutaneous-exam procedure and the melanoma-specific paragraph); skin exams explicitly not shown to reduce deaths; cutaneous melanoma only (ocular and mucosal out of scope); mobile-app passage is research-only.

### COND-non-melanoma-skin-cancer-screening

Disposition: Supported with limits.
Direct evidence read: P-9c1f0e83492b498b9ed2-1, -6 through -11 (same shared skin-screening page as the melanoma cell: self-exam plus clinical exam, no shown mortality reduction, trials pointer, full risks).
Limits: shared skin-site page; the melanoma-specific sentences inside passage -6 (naked-eye visibility, epidermis/demis growth, melanoma curability) are not NMSC evidence and must not be presented as such; NMSC applicability rests on the general skin-exam procedure and risk text only; BCC/precancer incidence-scope note preserved (educational BCC coverage is broader than GCO incidence, which excludes BCC).

### COND-uterine-corpus-cancer-screening

Disposition: Supported with limits.
Direct evidence read: P-344009f9656dbdb3ea51-1 (endometrial cancer usually symptomatic and found early with good recovery chance; no standard or routine screening test), -5 (endometrial sampling not proven to cut deaths; procedure description; abnormal-bleeding prompt), -6 (trials pointer), -7 through -9 (risks: no benefit if advanced, false negatives, false positives).
Limits: endometrial scope only; uterine sarcoma not covered and no endometrial passage represents all C54 disease; same-document studied-test segments are tagged to another category (diagnostic_tests/side_effects batch scope, one already flagged as wrong-topic for treatment side effects); named as leads only, not processed here.

## Insufficient (2)

### COND-bladder-cancer-screening

Disposition: Insufficient.
Direct evidence read: P-73c1d942cf4c01a78564-1 (generic screening intro, flagged short; no bladder-specific test or recommendation content), -3 (bladder-specific risks: hematuria-testing false positives, cystoscopy follow-up, false negatives; Updated April 27, 2023).
Why insufficient: risks text alone cannot carry the cell; no test inventory and no routine-screening recommendation statement exist in the direct set. General overview passages add screening concepts only and cannot be promoted to disease-specific coverage.
Exact missing scope: which tests screen for bladder cancer and the source-stated recommendation status. Adjacent lead (not processed, other-category scope): same-document segment P-73c1d942cf4c01a78564-2.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

### COND-liver-cancer-screening

Disposition: Insufficient.
Direct evidence read: P-f7c23dc25652d5bb7ff5-1 (generic screening intro; no liver-specific test or recommendation content), -6 (liver-specific risks: false negatives, false positives, biopsy complications including hemorrhage, bile leak, needle-path spread; Updated May 15, 2024).
Why insufficient: risks text alone cannot carry the cell; no test inventory and no who-should-be-screened statement exist in the direct set. General overview passages add screening concepts only and cannot be promoted to disease-specific coverage. Liver/bile-duct separation preserved (no extrahepatic bile-duct material used).
Exact missing scope: which tests screen for liver cancer and the source-stated eligible population. Adjacent leads (not processed, other-category scope): same-document segments P-f7c23dc25652d5bb7ff5-2 through -5.
Gap class: honest permissible gap; no retrieval proposed (outside the agreed launch offer).

## Not demonstrated (9)

Nine cells carry no direct candidates; the only retained material is the 23 shared general passages from the NCI Cancer Screening Overview PDQ plus the WHO general screening passage. Every general passage was read in full and each is flagged General context only. Per the queue routing action, disease-specific answers stay unavailable on general text alone, and no absence-of-screening claim is inferred from a missing page. None of these cells is marked Not applicable: that disposition needs an evidence-backed rationale, and no evidence here states anything about these cancers. General text was never silently promoted to cancer-specific coverage.

### COND-brain-cns-cancer-screening

Disposition: Not demonstrated. No direct candidates. General passages only (screening concepts, risks, study designs; adult/childhood and benign/malignant distinctions from the queue boundary preserved by non-use). Malignant-primary scope preserved by keeping the cell empty.

### COND-hodgkin-lymphoma-screening

Disposition: Not demonstrated. No direct candidates. General passages only.

### COND-kidney-cancer-screening

Disposition: Not demonstrated. No direct candidates. General passages only. RCC-route boundaries from settled decisions untouched.

### COND-leukaemia-screening

Disposition: Not demonstrated. No direct candidates. General passages only. Subtype boundaries (AML/CLL/ALL/CML) preserved by keeping the cell empty; no subtype claim made.

### COND-mesothelioma-screening

Disposition: Not demonstrated. No direct candidates. General passages only. Multi-site scope kept honest by keeping the cell empty.

### COND-non-hodgkin-lymphoma-screening

Disposition: Not demonstrated. No direct candidates. General passages only. No subtype claim made.

### COND-penile-cancer-screening

Disposition: Not demonstrated. No direct candidates. General passages only. Batch-01 penile diagnosis/treatment candidates untouched and not reopened.

### COND-salivary-gland-cancer-screening

Disposition: Not demonstrated. No direct candidates. General passages only.

### COND-vaginal-cancer-screening

Disposition: Not demonstrated. No direct candidates. General passages only.

## Cross-references to authorized batch evidence

None used. No authorized batch retrieved screening-scope text: batch-01 covers brain/penile diagnosis and treatment only; B02 covers diagnosis/treatment breadth; B03 covers risk breadth; B04 covers supportive care; B05 covers supportive breadth; B06 covers side effects (its B06 report explicitly refuses screening leads as wrong topic); B07 covers side-effects breadth. No overlap exists between any screening COND cell and any authorized retrieval request, so every disposition above rests on retained evidence alone.

## Proposed additional requests

None. Screening categories are conditional checks outside the retrieval batch plan (plan: conditionals stay outside; decisions: one finite disposition pass, no automatic retrievals), and the core L012 categories do not include screening, so no screening gap affects the agreed launch offer. The 4 stored-or-pending cells (breast, cervical, colorectal, ovarian) are all Supported, which removes any stored-content risk. All 11 open cells (2 Insufficient, 9 Not demonstrated) are documented as honest permissible gaps with exact missing scope named above.

## Rights uncertainties

All dispositions: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred. NCI passages (US01/US02) are NCI text candidates with component review required, per queue route notes. MedlinePlus passage (US04) is an approved-family summary. NZ passage (NZ01) is Te Aho text (all-rights-reserved context per B02 observation; no new grant). WHO passages (GL01) carry the WHO commercial exclusion per settled decisions. ES passages (ES01) are Spanish national programme text retained in Spanish and scoped to Spain. Syndication footers observed inside NCI texts are noted, not treated as grants.

## Fidelity notes

All 127 direct and 23 general passage bodies read in full from the retained index, not from headings. Fixed-queue input hashes re-verified unchanged for all five recorded inputs (batch plan JSON, routing matrix, decisions file, retained index, publication gates). No other batch IDs processed: same-document segments tagged to diagnostic_tests, side_effects, and other categories were named as leads where relevant but never read for content or used. One source-text spelling slip observed (prostate PSA passage, "Preventive Serves Task Force") and preserved as published with no correction. No individualized medical advice is given or implied anywhere above; eligibility and schedule statements are source-stated population facts with jurisdiction labels.

## Preserved untouched

128 original accepted reviews, 29 confirmed replacements, 8 archive checks, 5 primary switches, all companions and limits, batch-01 owner-approved candidates, both publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. Batch-01's four eligible candidates were not reopened. NHS stays optional and no NHS passage was needed here.

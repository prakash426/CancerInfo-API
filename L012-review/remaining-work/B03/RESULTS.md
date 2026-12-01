# B03 results: G-RISK-B breadth supplements (2 requests)

Date: 2026-11-22. Retrieval session timestamp (UTC): 2026-11-22T06:05:25Z.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, remaining-work queue, QUILL decisions file, retained passage index, routing matrix, 200-item review, batch-01 approval packet and publication gates.
Scope: one bounded pass over the named routes per request plus already-approved source alternatives. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

Both requests: Suitable with exact limits. 6 candidates saved. No request needed a second pass.

### SUP-004, C08-R03, general leukaemia risk

Result: Suitable with exact limits, three candidates (labeled subtype sections beyond AML; no general leukaemia-wide risk list exists in the approved sources checked).
Candidate 1: [adult ALL risk passage](./passages/SUP-004-C01-ALL-NCI-risk.txt), SHA-256 `b45e7b8dd9b8c26fc10aa5926a49995bcbd7dd171dba5bc5327e73883751ebaa` (1,965 bytes). Source: NCI Acute Lymphoblastic Leukemia Treatment (PDQ), patient version. Publisher date on page: Updated May 12, 2025. Risk framing plus six listed factors (male, White, older than 70, past chemo/radiation, environmental radiation, genetic disorders including Down syndrome).
Candidate 2: [CLL cause and risk passage](./passages/SUP-004-C02-CLL-MedlinePlus-risk.txt), SHA-256 `9e97e6b2bae4c9c3a715edc21ba90a245cc491e252fc67bb809a146906cf2539` (907 bytes). Source: MedlinePlus Chronic Lymphocytic Leukemia (NIH: National Cancer Institute attribution). Page footer: Last updated November 27, 2023. DNA-change cause with unknown trigger plus four listed factors (older age with over-50 note, family history, White race/ethnicity, Agent Orange and other chemicals).
Candidate 3: [CML cause and risk passage](./passages/SUP-004-C03-CML-MedlinePlus-risk.txt), SHA-256 `f353f802156ba7337fc7439342239f680ab79c5dc30b86553a00cab9e976f27c` (1,101 bytes). Source: MedlinePlus Chronic Myeloid Leukemia (NIH: National Cancer Institute attribution). Page footer: Last updated November 9, 2023. Philadelphia chromosome / BCR-ABL mechanism with lifetime-acquired bounds plus three listed factors (older age, slightly more common in men, high-dose radiation).
Exact limits: ALL versus CLL versus CML scope kept per file; accepted AML passage keeps its limit and no candidate generalizes to all leukaemia; childhood scopes excluded; no universal stage schema or blended-subtype claim made.
Leads: adult ALL PDQ fetched and used; adult AML PDQ fetched with no new passage (acceptance stands, closed check not repeated); MedlinePlus leukemia fetched and re-confirmed as the thin 2-sentence pointer already reviewed plus a cause-unknown note, so no passage was saved from it; NCI CLL and CML PDQs fetched as approved alternatives but neither General Information section carries a risk subsection; NCI hairy cell PDQ fetched with zero risk mentions; MedlinePlus CLL and CML subtype pages fetched and used; both childhood leads not fetched per the childhood boundary.

### SUP-023, C24-R03, general uterine risk

Result: Suitable with exact limits, three candidates.
Candidate 1: [endometrial risk passage](./passages/SUP-023-C01-endometrial-NCI-risk.txt), SHA-256 `1097b866a8b1a9fbb2a1238d31978386cdc71ab63c37ea3940d1ccebff2fbeee` (4,064 bytes). Source: NCI Endometrial Cancer Causes, Risk Factors, and Prevention. Publisher date on page: Updated May 6, 2025. Page-level risk/protective framing plus four non-estrogen factor subsections (hyperplasia, tamoxifen with raloxifene non-risk note, obesity/weight/metabolic/diabetes cluster, Lynch/Cowden/family-history genetics).
Candidate 2: [sarcoma risk passage](./passages/SUP-023-C02-sarcoma-NCI-risk.txt), SHA-256 `bb3ad1fc5ad8a3211722043619ce6f0942e97abc19d3c7ca19a5f7b1f7eb3f4b` (1,061 bytes). Source: NCI What Is Uterine Sarcoma? Publisher date on page: Updated March 14, 2025. Two listed factors (pelvic radiation, tamoxifen) with annual pelvic exam and bleeding-report advice.
Candidate 3: [general uterine risk list](./passages/SUP-023-C03-uterine-MedlinePlus-risk.txt), SHA-256 `63b4b8f8e6ce125111084cefd3282cdbf030dfe22937b60ade892ddecbf7cff0` (1,399 bytes). Source: MedlinePlus Uterine Cancer (NIH: National Cancer Institute attribution). Page footer: Last updated August 3, 2026. Postmenopausal framing with hormone-balance mechanism, nine endometrial factors, and two sarcoma factors, split kept.
Exact limits: endometrial versus sarcoma scope kept per file and per list label; accepted estrogen passage keeps its limit and its subsection was read but excluded from Candidate 1 with no double-count; source typo preserved exactly (`haveLynch`); prevention and trial sections read and excluded; no blended corpus claim made.
Leads: NCI endometrial causes page and NCI sarcoma page fetched and used; MedlinePlus uterine page fetched and used; Te Aho uterine page fetched as a named route and read in context (substantive 11-item NZ general list with a `breast of bowel` source typo) but no passage was saved from it since NCI plus MedlinePlus already cover endometrial and sarcoma scope, and its footer is all-rights-reserved.

## Rights uncertainties

All 6 candidates: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred.
NCI evidence observed: footer reuse notice (reuse per NCI guidance, credit NCI, link original title) and, on the PDQ page, PDQ permission terms (text conditions; images permission-gated). No images sit in any saved passage.
MedlinePlus evidence observed: NLM footer with Copyright, NLM Web Policies, and Guidelines for Links; no reuse grant on the page itself; each used summary carries an NIH: National Cancer Institute attribution line; link targets not retrieved.
Te Aho evidence observed (no passage saved): all-rights-reserved footer requiring written permission.
Plan route notes preserved for every candidate, including asset and third-party exclusions.

## Fidelity notes

Passages are saved exactly as retrieved in processed-text form, with dictionary and site link markup retained and no silent edits. Page chrome and out-of-locator sections were read in context and are listed as omissions in the evidence JSON. No truncation inside any locator; the one intentional omission (the accepted Estrogen subsection inside the endometrial risk section) is recorded in the candidate limits and omissions. Two source-text slips observed and preserved exactly with no correction: `haveLynch` (SUP-023-C01) and `breast of bowel` (Te Aho page, no passage saved). Two build-script slicing errors were caught on verification and corrected before finalizing (wrong Key Points slice for SUP-004-C01, missed intro for SUP-023-C01); both files were rebuilt and re-verified, and the corrections are logged in the evidence JSON.

## Remaining gaps and next decisions

No blocking candidate gap remains for these two cells. The next specific decisions are the already separate gates: exact use rights, provenance and label enforcement, and technical validation. No broader searching is proposed.
Preserved untouched: accepted AML and estrogen passages with their limits, all other previously accepted passages and limits for these cells, 29 confirmed replacements, 8 archive checks, 5 primary switches, publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), batch-01 owner-approved candidates, planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. No other batch IDs were processed.

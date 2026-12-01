# B07 results: G-FX-B side effects breadth (2 requests)

Date: 2026-11-22. Retrieval session timestamp (UTC): 2026-11-22T06:53:44Z.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, remaining-work queue, QUILL decisions file.
Scope: one bounded pass over the named routes per request plus already-approved source alternatives. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

SUP-018: Suitable with exact limits, three candidates saved. SUP-003: Insufficient, documented gap with an owner decision as the next action. No request needed a second pass.

### SUP-003, C06-R08, Hodgkin acute effects

Result: Insufficient, no candidates. The accepted adult late-effects passage stands with its limit; no acute treatment effects text was found in the bounded pass.

Leads: adult Hodgkin PDQ fetched and reviewed in full (Updated October 15, 2026): the side-effects subsection holds the already-retained late-effects list plus a pointer to the general NCI Side Effects page for effects that begin during treatment, and the chemotherapy, radiation, targeted, immunotherapy, and transplant sections describe treatments with no acute effects text. Childhood PDQ not fetched per the childhood boundary. NHS Hodgkin treatment fetched (last reviewed 14 October 2025): treatment descriptions with effects pointers to Macmillan and Cancer Research UK, no acute effects explanation, so no passage was saved. MedlinePlus Hodgkin encyclopedia article fetched (review date 2/3/2025): modality list without effects explanation, long-term complications already in retained scope, one side-effects pointer line, so no passage was saved. NCI side-effects hub fetched: generic intro plus a navigation list of side-effect topic links, navigation-only with no Hodgkin-specific text, so no passage was saved.

Next action: owner decision needed. Options are authorizing general-modality acute-effects text with explicit general-scope labels, narrowing the offered side-effects scope to the accepted late effects, or approving an additional Hodgkin-specific source. No further searching is authorized under the G-FX-B stop rule.

### SUP-018, C20-R08, non hormone prostate effects

Result: Suitable with exact limits, three candidates.
Candidate 1: [surgery passage](./passages/SUP-018-C01-prostate-NCI-surgery-effects.txt), SHA-256 `1f6483a2ee75f979d8af15507a8c75ee6c6c4baa6128a8b610c09080421e05bb` (7,235 bytes). Source: NCI Prostate Cancer Treatment (PDQ), patient version. Publisher date on page: Updated December 20, 2024. Covers prostatectomy types, lymphadenectomy, TURP, the nerve-sparing note, and possible problems after surgery (impotence, urine/stool leakage, penis shortening, inguinal hernia with bounds).
Candidate 2: [radiation passage](./passages/SUP-018-C02-prostate-NCI-radiation-effects.txt), SHA-256 `399abb14b434709ff44405b228de58bf14f18d99988026639a73e392b99eaeca` (5,220 bytes). Source: same NCI page (shared page, separate acceptance result). Covers external, internal, and radiopharmaceutical radiation with radiation-specific effects (schedule-dependent hypofractionation risk, bladder/gastrointestinal second-cancer risk, impotence and urinary problems that may worsen with age).
Candidate 3: [NHS surgery passage](./passages/SUP-018-C03-prostate-NHS-surgery-effects.txt), SHA-256 `c14e242cb8bc48ea7230348da1484c479b2ba9132e65c97ed03750479516c31f` (820 bytes). Source: NHS Treatment for prostate cancer, page last reviewed 31 July 2025, next review due 31 July 2028. Covers post-prostatectomy incontinence, erectile dysfunction, orgasm problems, and the fertility bound in plain language.
Exact limits: surgery versus radiation scope kept per file; US versus UK jurisdiction kept; hormone, chemotherapy, targeted, immunotherapy, bisphosphonate, and bone-pain sections outside all three passages; accepted hormone list plus management pair keeps its hormone-therapy limit; TURP benign-disease context, radium-223 bone-spread bound, and hernia comparison bounds preserved; investigational cryosurgery effects sentence read and excluded as clinical-trial context; third-party link targets not retrieved.
Leads: NCI prostate PDQ and NHS prostate treatment pages fetched and used. Hormone fact sheet not refetched (already-retained pair; closed checks are not repeated). Screening PDQ fetched and excluded as screening scope.

## Rights uncertainties

All 3 candidates: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred.
NCI evidence observed: footer reuse notice (reuse per NCI guidance, credit NCI, link original title) and PDQ permission terms (text conditions; images permission-gated).
NHS evidence observed: Crown copyright footer; no reuse grant on the page; unchanged-copy rights unchanged per decisions.
MedlinePlus evidence observed (no passage saved): A.D.A.M. footer, personal noncommercial viewing with prior written consent required for other use.
WHO evidence: no WHO material used in this batch; the SUP-002 noncommercial-only exclusion is preserved untouched.
Plan route notes preserved for every candidate, including asset and third-party exclusions.

## Fidelity notes

Passages are saved exactly as retrieved in processed-text form, with dictionary, drug, and site link markup retained and no silent edits. Page chrome and out-of-locator sections were read in context and are listed as omissions in the evidence JSON. No truncation inside any locator. No eligible-text transformation is proposed; the saved files are raw evidence only. One source-text slip observed outside all saved passages on the adult Hodgkin PDQ (targeted-therapy drug list introduced as treating renal cell cancer); preserved as observed with no correction and no passage saved from that section. NHS spellings preserved as published.

## Remaining gaps and next decisions

SUP-018 has no blocking candidate gap; its next decisions are the already separate gates: exact use rights, provenance and label enforcement, and technical validation. SUP-003 remains a documented gap pending the owner decision above; chemotherapy, targeted, immunotherapy, and bisphosphonate prostate effects also stay outside the SUP-018 passages because those page sections carry no effects text. No broader searching is proposed.
Preserved untouched: the SUP-003 late-effects acceptance and the SUP-018 hormone pair with its limit, 29 confirmed replacements, 8 archive checks, 5 primary switches, publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), batch-01 owner-approved candidates, planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. No other batch IDs were processed.

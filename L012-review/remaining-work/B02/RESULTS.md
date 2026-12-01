# B02 results: G-DX-B and G-TX-B breadth supplements (12 requests)

Date: 2026-11-22. Retrieval session timestamp (UTC): 2026-11-22T05:51:01Z.
Machine readable twin: [evidence JSON](./EVIDENCE.json).
Planning sources (read only, unchanged): batch plan JSON and MD, remaining-work queue, QUILL decisions file.
Scope: one bounded pass over the named routes per request plus already-approved source alternatives. Outcomes below are candidate review results, not corpus promotion or publication approval.

## Outcomes

All 12 requests: Suitable with exact limits. 18 candidates saved. No request needed a second pass.

### SUP-002, C05-R06, colon and broader rectal treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [colon treatment passage](./passages/SUP-002-C01-colon-NCI-treatment.txt), SHA-256 `b8e2393e3aae2142aead9a19853ea4fad0f6c866d758b741b930e39d170ba697` (21,818 bytes). Source: NCI Colon Cancer Treatment (PDQ), patient version. Publisher date on page: Updated May 16, 2025. Covers five treatment types with drug lists plus stage 0-III settings.
Candidate 2: [rectal treatment passage](./passages/SUP-002-C02-rectal-NCI-treatment.txt), SHA-256 `8c364250761dc22363f7784a4ef189777a8633ede3fbe9a8593e026f894a5eb0` (24,137 bytes). Source: NCI Rectal Cancer Treatment (PDQ), patient version. Publisher date on page: Updated May 16, 2025. Covers seven treatment types (including chemoradiation and active surveillance) plus stage 0-III settings beyond stage IV and recurrent disease.
Exact limits: colon versus rectal scope kept per file; stage IV/recurrent sections outside both passages; accepted stage IV rectal passage keeps its limit; anal-cancer treatment not covered by either page; image assets excluded from text use.
Leads: both PDQ pages fetched and used. Prevention page fetched and excluded as prevention scope; research page fetched and excluded as research scope; childhood lead not fetched per the childhood boundary. WHO fact sheet fetched (HTTP 200, substantive including a Treatment section) and excluded: the plan lead restriction keeps it noncommercial-only and excluded from commercial use, so no passage was saved from it.

### SUP-007, C09-R06, broader adult lip/oral-cavity treatment

Result: Suitable with exact limits. Candidate [treatment overview passage](./passages/SUP-007-C01-lip-oral-NCI-treatment.txt), SHA-256 `032f777d7393aadae4b74e5560521e9d824121e86ec6f17701b0e697727b1fc7` (11,429 bytes). Source: NCI Lip and Oral Cavity Cancer Treatment (PDQ), patient version. Publisher date on page: Updated May 16, 2025.
Why it passes: a general adult overview (team planning, surgery, radiation, immunotherapy with bounds) beyond the accepted stage I subsite passage, which keeps its limit. Not boilerplate without types.
Leads: adult PDQ fetched and used. Childhood lead not fetched per the childhood boundary. MedlinePlus oral cancer fetched; its treatment text is a single thin sentence, so no passage was saved from it.

### SUP-009, C11-R06, broader lung treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [NSCLC treatment passage](./passages/SUP-009-C01-NSCLC-NCI-treatment.txt), SHA-256 `5d96f2b33daa28ab7db0a7234cdc6b7e6dd07865ee60bc3f2b3a3e0efa397896` (20,026 bytes). Source: NCI Non-Small Cell Lung Cancer Treatment (PDQ), patient version. Publisher date on page: Updated October 15, 2026. Covers nine treatment types with drug lists.
Candidate 2: [SCLC treatment passage](./passages/SUP-009-C02-SCLC-NCI-treatment.txt), SHA-256 `3f34db89134b543a6842ddecba8f3fdaeda5213e60e0a94976db79c20b4948b9` (11,766 bytes). Source: NCI Small Cell Lung Cancer Treatment (PDQ), patient version. Publisher date on page: Updated October 15, 2026. Covers seven treatment types with SCLC-specific bounds.
Exact limits: NSCLC versus SCLC scope kept per file; accepted stage IIIA NSCLC passage keeps its limit; technique bounds preserved (brain radiosurgery, airway delivery, surgery rarity in SCLC); image assets excluded from text use.
Leads: both PDQ pages fetched and used. Research page fetched and excluded as research scope. Both childhood histology leads not fetched per the childhood boundary. MedlinePlus lung cancer fetched; brief by-type pointers only, so no passage was saved from it.

### SUP-010, C12-R04, melanoma biopsy pathway

Result: Suitable with exact limits. Candidate [diagnosis passage](./passages/SUP-010-C01-melanoma-NCI-diagnosis.txt), SHA-256 `1b4cc3f35300a5dae9d2ac643615ab4cfd12909ac3036404ec116d1be1b90f94` (4,082 bytes). Source: NCI Melanoma Treatment (PDQ) General Information, patient version. Publisher date on page: Updated May 16, 2025.
Why it passes: walks history, physical exam, skin exam, then biopsy with pathologist review (second-pathologist option, gene-change testing) and four biopsy types (shave, punch, incisional, excisional). Not an exam-description-alone passage; accepted exam/dermoscopy/photo passage keeps its limit.
Leads: NCI PDQ fetched and used; shared page also serves SUP-011 with a separate acceptance result. Te Aho melanoma fetched as an available alternative (substantive Biopsy subsection); NCI candidate suffices.

### SUP-011, C12-R06, broader melanoma treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [NCI treatment passage](./passages/SUP-011-C01-melanoma-NCI-treatment.txt), SHA-256 `ac6af2053da17bb5da09eabca7fde0afaaba412acf79d9f608af9093c65dd5f1` (18,069 bytes). Source: NCI Melanoma Treatment (PDQ), patient version. Publisher date on page: Updated May 16, 2025. Covers six treatment types with drug lists plus stage 0, I, II, and resectable stage III settings.
Candidate 2: [NHS treatment passage](./passages/SUP-011-C02-melanoma-NHS-treatment.txt), SHA-256 `fc8af7f8e3728a94e029502de1d37d8c486ef13631edb48bf6da21485085600d` (3,874 bytes). Source: NHS Treatment for melanoma skin cancer, page last reviewed 15 July 2026, next review due 15 July 2029. Covers triage, surgery, radiotherapy, targeted/immunotherapy with gene-test note, and bounded chemotherapy.
Exact limits: US versus UK jurisdiction kept; advanced settings outside both passages; advanced NCI and NHS sections read and excluded; tebentafusp list entry noted without a cutaneous indication claim; third-party link targets not retrieved.
Leads: NCI PDQ and NHS pages fetched and used. Prevention page fetched and excluded as prevention scope. Childhood lead not fetched per the childhood boundary. Te Aho treatment text is a single thin sentence; no passage saved from it.

### SUP-012, C13-R04, mesothelioma diagnostic modality detail

Result: Suitable with exact limits. Candidate [diagnosis passage](./passages/SUP-012-C01-mesothelioma-NCI-diagnosis.txt), SHA-256 `6a0a8cc45020987c40ee755172fdf25f71e5454beb10ff83f132ef9c7552e255` (6,636 bytes). Source: NCI Mesothelioma Diagnosis and Prognosis. Publisher date on page: Updated May 16, 2025.
Why it passes: names diagnostic test modalities beyond the intro workup: chest x-ray, CT scan, biopsy, five tissue-collection procedures (FNA, thoracoscopy, thoracotomy, peritoneoscopy, open biopsy), and three laboratory tests on samples (cytologic exam, immunohistochemistry, electron microscopy). Intro passage keeps its limit; not a second-opinion paragraph alone.
Exact limits: pleural and peritoneal sampling scope; second-opinion and prognosis sections read and excluded; Terese Winslow credited images excluded from text use.
Leads: NCI diagnosis page fetched and used. Childhood lead not fetched per the childhood boundary.

### SUP-013, C14-R06, aggressive NHL treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [aggressive NHL passage](./passages/SUP-013-C01-NHL-aggressive-NCI-treatment.txt), SHA-256 `8764d8dcc777e7e8d13d2b252a1c8550e56b8716b6be7744084d88ae20d18523` (9,351 bytes). Source: NCI Non-Hodgkin Lymphoma Treatment (PDQ), patient version. Publisher date on page: Updated October 15, 2026. Covers stage/contiguity-grouped aggressive options, four subtype-specific paragraphs, and lymphoblastic plus Burkitt sections.
Candidate 2: [NHS treatment passage](./passages/SUP-013-C02-NHL-NHS-treatment.txt), SHA-256 `577bebdd09338732f66b531ddfb443d997243d1fa80ef3fa3e30f95cbed3a8da` (4,793 bytes). Source: NHS Treatment for non-Hodgkin lymphoma, page last reviewed 10 March 2026, next review due 10 March 2029. Covers fast/slow-growing distinction, modality settings, transplant, watch and wait, and fertility.
Exact limits: aggressive scope with subtype distinctions kept; indolent passage keeps its limit; fast versus slow growing preserved on the NHS file; advanced/palliative sections read and excluded; third-party link targets not retrieved.
Leads: adult NHL PDQ and NHS pages fetched and used. AIDS-related and mycosis fungoides PDQs fetched and recorded as distinct-subtype scope, not needed. Childhood lead not fetched per the childhood boundary. Te Aho lymphoma fetched; brief type list only, so no passage was saved from it.

### SUP-014, C15-R04, NMSC biopsy pathway

Result: Suitable with exact limits. Candidate [diagnosis passage](./passages/SUP-014-C01-NMSC-NCI-diagnosis.txt), SHA-256 `c65645f8af23849b201e62ce04aad90df47fbb3f5c292dc3a1a5461fc6cf9ab7` (3,286 bytes). Source: NCI Skin Cancer Treatment (PDQ) General Information, patient version. Publisher date on page: Updated May 1, 2025.
Why it passes: walks history, physical exam, skin exam, then skin biopsy with pathologist review and four biopsy types (shave, punch, incisional, excisional). Not a lesion-description-alone passage; accepted SCC appearance passage keeps its narrow limit.
Leads: single NCI lead fetched and used; shared page also serves SUP-015 with a separate acceptance result.

### SUP-015, C15-R06, SCC treatment

Result: Suitable with exact limits. Candidate [SCC treatment passage](./passages/SUP-015-C01-SCC-NCI-treatment.txt), SHA-256 `ab2da4d68abab1c7cbf76be66b6952962096863b37808422556783c87f2e6c80` (3,281 bytes). Source: NCI Skin Cancer Treatment (PDQ), patient version. Publisher date on page: Updated May 1, 2025.
Why it passes: explains SCC treatment across localized, metastatic/non-locally-treatable, and recurrent non-metastatic settings with bounds (PDT for stage 0 in situ; named immunotherapy drugs for metastatic disease). BCC passage keeps its limit; actinic keratosis precancer kept out of scope.
Leads: NCI PDQ fetched and used. Prevention page fetched and excluded as prevention scope. Childhood lead not fetched per the childhood boundary. NHS NMSC page fetched but never distinguishes SCC from BCC, so it cannot carry SCC scope labels and no passage was saved from it.

### SUP-019, C21-R06, broader salivary treatment

Result: Suitable with exact limits. Candidate [treatment passage](./passages/SUP-019-C01-salivary-NCI-treatment.txt), SHA-256 `71f6d342e4f99729f9f6626f98cedcf25591cb9d50b852a3e90ed47328e27200` (17,189 bytes). Source: NCI Salivary Gland Cancer Treatment (PDQ), patient version. Publisher date on page: Updated March 14, 2025.
Why it passes: broader adult treatment beyond stage III low/high-grade settings: three treatment types explained plus stage I and II low-grade/high-grade options. Stage III passage keeps its limit; not boilerplate without types. One source grammar slip preserved exactly as published ("to kill any cancer that are left"); no correction applied.
Exact limits: stage I-II plus general overview; stage III/IV/recurrent sections outside the passage; low versus high grade bounds preserved; no minor-gland-specific claim made.
Leads: adult PDQ fetched and used. Childhood lead not fetched per the childhood boundary.

### SUP-021, C23-R06, broader thyroid treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [overview plus stages I-III passage](./passages/SUP-021-C01-thyroid-NCI-treatment.txt), SHA-256 `d265d0908221ec70507c7405ffe61142fcebbb77fc7e3317c88b3056a61b844e` (20,261 bytes). Source: NCI Thyroid Cancer Treatment (PDQ), patient version. Publisher date on page: Updated February 12, 2025. Covers six treatment types plus localized/regional stages I-III papillary/follicular options.
Candidate 2: [medullary and anaplastic passage](./passages/SUP-021-C02-thyroid-medullary-anaplastic-NCI-treatment.txt), SHA-256 `402b993ae737f62780a9003fffb60926a4d66cc79852af9937c8f3b97094d862` (6,813 bytes). Source: same NCI page (shared page, separate acceptance result). Covers medullary (including the explicit no-RAI statement) and anaplastic treatment with bounds.
Exact limits: stage IV and recurrent papillary/follicular sections outside both files; accepted stage IV swap keeps its narrow limit; RAI, BRAF-mutation, and palliative bounds preserved.
Leads: NCI PDQ fetched and used for both candidates. Research page fetched and excluded as research scope. Childhood lead not fetched per the childhood boundary. MedlinePlus, Te Aho, and NHS thyroid pages fetched as available alternatives (NHS substantive); NCI pair already covers settings and subtypes.

### SUP-024, C25-R06, broader vaginal treatment

Result: Suitable with exact limits, two candidates.
Candidate 1: [NCI treatment passage](./passages/SUP-024-C01-vaginal-NCI-treatment.txt), SHA-256 `7b20aa0998b7aa74998f4aab66f332c1542e8fb39314dc3acfbe3a711368ea6e` (8,896 bytes). Source: NCI Vaginal Cancer Treatment (non-PDQ summary). Publisher date on page: Updated April 5, 2023. Covers surgery (VaIN and vaginal cancer procedures), external/internal radiation, and systemic/regional/topical chemotherapy.
Candidate 2: [NHS treatment passage](./passages/SUP-024-C02-vaginal-NHS-treatment.txt), SHA-256 `1b2f969b0cc28b9a4082b86f93ae5a20756a1e6451574465d8e586557a459cb2` (3,274 bytes). Source: NHS Treatment for vaginal cancer, page last reviewed 07 November 2023, next review due 07 November 2026. Covers radiotherapy as main treatment, bounded surgery with reconstruction note, and chemoradiotherapy.
Exact limits: beyond stage I settings; stage I passage keeps its limit; VaIN procedures labeled precancer context; investigational, side-effect, trial, and follow-up sections read and excluded; image asset and third-party link targets excluded.
Leads: NCI and NHS pages fetched and used. MedlinePlus vaginal cancer fetched; one thin treatment sentence, so no passage was saved from it.

## Rights uncertainties

All 18 candidates: rights status Unresolved. Exact-use and publication permission sit in a separate gate and no permission was inferred.
NCI evidence observed: footer reuse notice (reuse per NCI guidance, credit NCI, link original title) and, on PDQ pages, PDQ permission terms (text conditions; images permission-gated, including Terese Winslow credited images).
NHS evidence observed: Crown copyright footer; no reuse grant on the page; unchanged-copy rights unchanged per decisions.
WHO evidence observed: substantive treatment text exists on the colorectal fact sheet, but the plan lead restriction keeps it noncommercial-only and excluded from commercial use; no passage saved, no new grant.
Te Aho evidence observed (no passages saved): all-rights-reserved footer requiring written permission.
Plan route notes preserved for every candidate, including asset and third-party exclusions.

## Fidelity notes

Passages are saved exactly as retrieved in processed-text form, with dictionary, drug, and site link markup retained and no silent edits. Page chrome and out-of-locator sections were read in context and are listed as omissions in the evidence JSON. No truncation inside any locator. One source-text grammar slip observed (SUP-019-C01, "to kill any cancer that are left") and preserved exactly with no correction. NHS spellings preserved as published.

## Remaining gaps and next decisions

No blocking candidate gap remains for these twelve cells. The next specific decisions are the already separate gates: exact use rights, provenance and label enforcement, and technical validation. No broader searching is proposed.
Preserved untouched: all previously accepted passages and limits for these cells, 29 confirmed replacements, 8 archive checks, 5 primary switches, publication holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017), batch-01 owner-approved candidates, planning files, original reports, retained corpus evidence, code, permissions, deployments, and task statuses. No other batch IDs were processed.

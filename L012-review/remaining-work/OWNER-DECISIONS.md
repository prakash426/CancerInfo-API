# Owner decisions: L012 remaining-work synthesis (11 batches)

Date: 2026-11-22. Worker: synthesis worker.
Machine readable twin: [owner decisions JSON](./OWNER-DECISIONS.json).
Ledger: [LEDGER.json](./LEDGER.json) (58 request outcomes, 125 conditional dispositions, file verification).

Scope: genuine decisions only. Each item below names affected IDs, the plain-language choice,
a recommendation, the evidence, and the consequences. Missing text and failed routes are
recorded as outcomes in the ledger, not as questions here. No rights are granted by this file;
it only asks.

## OD-01: Consolidated candidate approval request (32 candidates, exact hashes)

Affected IDs (19 requests): RET-001, RET-006, RET-007, RET-014, SUP-002, SUP-004, SUP-007,
SUP-009, SUP-010, SUP-011, SUP-012, SUP-013, SUP-014, SUP-015, SUP-018, SUP-019, SUP-021,
SUP-023, SUP-024.

Plain-language choice: approve exact use of the 32 listed passage files, each with its
recorded limits and labels, and clear them toward publication subject to the provenance,
label, and technical gates; or hold some or all of them.

Recommendation: approve exact use of all 32 hashes below with their ledger limits enforced
(jurisdiction, subtype, stage, age, companion, and unchanged-copy labels), and keep
publication gated on PC-02 (provenance and label enforcement) and PC-03 (technical
validation). The grouped rights question is identical for every candidate: NCI patient/PDQ
text (27 files), NHS unchanged-copy text (4 files), and MedlinePlus own summaries (3 files)
are all already-approved source families, and every file was verified byte for byte.

Evidence: [LEDGER.json](./LEDGER.json) file verification (all 32 sha256 plus byte counts
match across disk, RESULTS.md, and EVIDENCE.json); per-batch rights evidence (NCI footer
reuse notice plus PDQ permission terms with image gating; NHS Crown copyright with no reuse
grant; MedlinePlus NLM footer with NIH/NCI attribution); WHO noncommercial text excluded
with no passage saved; Te Aho all-rights-reserved pages read without saving. Rights status
is Unresolved on all 32 files, so nothing here is pre-cleared.

Consequences: approving closes 19 cells pending the PC-02/PC-03 gates. Holding any file
leaves its cell pending and the corresponding Insufficient-style gap stands. Partial
approval is possible per file hash; limits are not negotiable per file unless the owner
reopens the batch.

### Exact hashes under request

| Candidate | Request | Review | File | SHA-256 | Bytes |
|---|---|---|---|---|---|
| RET-001-C01 | RET-001 | C01-R07 | `B04/passages/RET-001-C01-bladder-NCI-followup-stress.txt` | `c0e2162ec93c1eb6447da140e7f62d226e3ecb46a392a22adc95ed3ce36ad43a` | 1099 |
| RET-001-C02 | RET-001 | C01-R07 | `B04/passages/RET-001-C02-bladder-NCI-cost.txt` | `87b5b20500543313191fdb306dd986b038915c3aabb854ce2dd2ab6e3f1530eb` | 771 |
| RET-006-C01 | RET-006 | C03-R07 | `B04/passages/RET-006-C01-breast-NCI-coping-followup.txt` | `2caa736b3c38d1c2aa0c6f755a01473cf6866b0e17b2cd6f413aa731cd6908dd` | 4306 |
| RET-007-C01 | RET-007 | C04-R07 | `B04/passages/RET-007-C01-cervical-NCI-followup.txt` | `0fce08cf81c7d9116c82892537e2365df6cc2ee863bb095f56c757543ddb51c3` | 1587 |
| RET-014-C01 | RET-014 | C08-R07 | `B04/passages/RET-014-C01-AML-NCI-supportive.txt` | `902f0017e489f85f0954589050cc35e64be0bda1396fa0020d34abaf428a51c6` | 1885 |
| SUP-002-C01 | SUP-002 | C05-R06 | `B02/passages/SUP-002-C01-colon-NCI-treatment.txt` | `b8e2393e3aae2142aead9a19853ea4fad0f6c866d758b741b930e39d170ba697` | 21818 |
| SUP-002-C02 | SUP-002 | C05-R06 | `B02/passages/SUP-002-C02-rectal-NCI-treatment.txt` | `8c364250761dc22363f7784a4ef189777a8633ede3fbe9a8593e026f894a5eb0` | 24137 |
| SUP-004-C01 | SUP-004 | C08-R03 | `B03/passages/SUP-004-C01-ALL-NCI-risk.txt` | `b45e7b8dd9b8c26fc10aa5926a49995bcbd7dd171dba5bc5327e73883751ebaa` | 1965 |
| SUP-004-C02 | SUP-004 | C08-R03 | `B03/passages/SUP-004-C02-CLL-MedlinePlus-risk.txt` | `9e97e6b2bae4c9c3a715edc21ba90a245cc491e252fc67bb809a146906cf2539` | 907 |
| SUP-004-C03 | SUP-004 | C08-R03 | `B03/passages/SUP-004-C03-CML-MedlinePlus-risk.txt` | `f353f802156ba7337fc7439342239f680ab79c5dc30b86553a00cab9e976f27c` | 1101 |
| SUP-007-C01 | SUP-007 | C09-R06 | `B02/passages/SUP-007-C01-lip-oral-NCI-treatment.txt` | `032f777d7393aadae4b74e5560521e9d824121e86ec6f17701b0e697727b1fc7` | 11429 |
| SUP-009-C01 | SUP-009 | C11-R06 | `B02/passages/SUP-009-C01-NSCLC-NCI-treatment.txt` | `5d96f2b33daa28ab7db0a7234cdc6b7e6dd07865ee60bc3f2b3a3e0efa397896` | 20026 |
| SUP-009-C02 | SUP-009 | C11-R06 | `B02/passages/SUP-009-C02-SCLC-NCI-treatment.txt` | `3f34db89134b543a6842ddecba8f3fdaeda5213e60e0a94976db79c20b4948b9` | 11766 |
| SUP-010-C01 | SUP-010 | C12-R04 | `B02/passages/SUP-010-C01-melanoma-NCI-diagnosis.txt` | `1b4cc3f35300a5dae9d2ac643615ab4cfd12909ac3036404ec116d1be1b90f94` | 4082 |
| SUP-011-C01 | SUP-011 | C12-R06 | `B02/passages/SUP-011-C01-melanoma-NCI-treatment.txt` | `ac6af2053da17bb5da09eabca7fde0afaaba412acf79d9f608af9093c65dd5f1` | 18069 |
| SUP-011-C02 | SUP-011 | C12-R06 | `B02/passages/SUP-011-C02-melanoma-NHS-treatment.txt` | `fc8af7f8e3728a94e029502de1d37d8c486ef13631edb48bf6da21485085600d` | 3874 |
| SUP-012-C01 | SUP-012 | C13-R04 | `B02/passages/SUP-012-C01-mesothelioma-NCI-diagnosis.txt` | `6a0a8cc45020987c40ee755172fdf25f71e5454beb10ff83f132ef9c7552e255` | 6636 |
| SUP-013-C01 | SUP-013 | C14-R06 | `B02/passages/SUP-013-C01-NHL-aggressive-NCI-treatment.txt` | `8764d8dcc777e7e8d13d2b252a1c8550e56b8716b6be7744084d88ae20d18523` | 9351 |
| SUP-013-C02 | SUP-013 | C14-R06 | `B02/passages/SUP-013-C02-NHL-NHS-treatment.txt` | `577bebdd09338732f66b531ddfb443d997243d1fa80ef3fa3e30f95cbed3a8da` | 4793 |
| SUP-014-C01 | SUP-014 | C15-R04 | `B02/passages/SUP-014-C01-NMSC-NCI-diagnosis.txt` | `c65645f8af23849b201e62ce04aad90df47fbb3f5c292dc3a1a5461fc6cf9ab7` | 3286 |
| SUP-015-C01 | SUP-015 | C15-R06 | `B02/passages/SUP-015-C01-SCC-NCI-treatment.txt` | `ab2da4d68abab1c7cbf76be66b6952962096863b37808422556783c87f2e6c80` | 3281 |
| SUP-018-C01 | SUP-018 | C20-R08 | `B07/passages/SUP-018-C01-prostate-NCI-surgery-effects.txt` | `1f6483a2ee75f979d8af15507a8c75ee6c6c4baa6128a8b610c09080421e05bb` | 7235 |
| SUP-018-C02 | SUP-018 | C20-R08 | `B07/passages/SUP-018-C02-prostate-NCI-radiation-effects.txt` | `399abb14b434709ff44405b228de58bf14f18d99988026639a73e392b99eaeca` | 5220 |
| SUP-018-C03 | SUP-018 | C20-R08 | `B07/passages/SUP-018-C03-prostate-NHS-surgery-effects.txt` | `c14e242cb8bc48ea7230348da1484c479b2ba9132e65c97ed03750479516c31f` | 820 |
| SUP-019-C01 | SUP-019 | C21-R06 | `B02/passages/SUP-019-C01-salivary-NCI-treatment.txt` | `71f6d342e4f99729f9f6626f98cedcf25591cb9d50b852a3e90ed47328e27200` | 17189 |
| SUP-021-C01 | SUP-021 | C23-R06 | `B02/passages/SUP-021-C01-thyroid-NCI-treatment.txt` | `d265d0908221ec70507c7405ffe61142fcebbb77fc7e3317c88b3056a61b844e` | 20261 |
| SUP-021-C02 | SUP-021 | C23-R06 | `B02/passages/SUP-021-C02-thyroid-medullary-anaplastic-NCI-treatment.txt` | `402b993ae737f62780a9003fffb60926a4d66cc79852af9937c8f3b97094d862` | 6813 |
| SUP-023-C01 | SUP-023 | C24-R03 | `B03/passages/SUP-023-C01-endometrial-NCI-risk.txt` | `1097b866a8b1a9fbb2a1238d31978386cdc71ab63c37ea3940d1ccebff2fbeee` | 4064 |
| SUP-023-C02 | SUP-023 | C24-R03 | `B03/passages/SUP-023-C02-sarcoma-NCI-risk.txt` | `bb3ad1fc5ad8a3211722043619ce6f0942e97abc19d3c7ca19a5f7b1f7eb3f4b` | 1061 |
| SUP-023-C03 | SUP-023 | C24-R03 | `B03/passages/SUP-023-C03-uterine-MedlinePlus-risk.txt` | `63b4b8f8e6ce125111084cefd3282cdbf030dfe22937b60ade892ddecbf7cff0` | 1399 |
| SUP-024-C01 | SUP-024 | C25-R06 | `B02/passages/SUP-024-C01-vaginal-NCI-treatment.txt` | `7b20aa0998b7aa74998f4aab66f332c1542e8fb39314dc3acfbe3a711368ea6e` | 8896 |
| SUP-024-C02 | SUP-024 | C25-R06 | `B02/passages/SUP-024-C02-vaginal-NHS-treatment.txt` | `1b2f969b0cc28b9a4082b86f93ae5a20756a1e6451574465d8e586557a459cb2` | 3274 |

## OD-02: SUP-003 Hodgkin acute-effects scope (G-FX-B stop rule)

Affected IDs (1 request): SUP-003 (C06-R08, Hodgkin acute effects).

Plain-language choice: (a) authorize labeled general-modality acute-effects text to sit
beside the accepted late-effects passage; (b) narrow the offered side-effects scope for
this cell to the accepted late effects; or (c) approve an additional Hodgkin-specific
source for a new bounded retrieval.

Recommendation: option (b), narrow to the accepted late effects. The bounded pass found
only late-effects, pointer, and navigation content in every approved source checked, and
the G-FX-B stop rule bars further searching without an owner decision. General acute-effects
text would carry wrong-scope risk for a disease cell, and no new source family is needed
for launch.

Evidence: [B07 results](./B07/RESULTS.md) SUP-003 section and [B07 evidence](./B07/EVIDENCE.json)
(four leads fetched and read in full: adult Hodgkin PDQ updated October 15 2026, NHS Hodgkin
treatment, MedlinePlus Hodgkin article, NCI side-effects hub; childhood PDQ excluded by
boundary; one off-topic drug-list slip observed outside all passages).

Consequences: option (b) closes the question with a documented honest gap for acute effects
and no further work. Option (a) would need a general-scope labeling rule that does not
currently exist (see OD-03). Option (c) would authorize exactly one new bounded retrieval
for this cell only.

## OD-03: General-modality companion rule for side effects (G-FX-CORE)

Affected IDs (19 requests): RET-002, RET-005, RET-008, RET-010, RET-013, RET-016, RET-018,
RET-020, RET-022, RET-024, RET-026, RET-028, RET-030, RET-034, RET-037, RET-038, RET-039,
RET-041, RET-043.

Plain-language choice: allow substantive general NCI modality pages (chemotherapy and
radiation side effects) to companion disease side-effect cells with explicit general-scope
labels; or keep the disease-specific standard so the 19 cells stay Insufficient pending
future disease-specific publication.

Recommendation: keep the disease-specific standard for launch. The general pages are
explicitly general across all cancers, no agreed general-companion rule exists for side
effects, and stretching general text into disease cells risks misattribution. The 19 gaps
are honest re-retrieve items, each gated on future NCI or NHS publication.

Evidence: [B06 results](./B06/RESULTS.md) pattern section and [B06 evidence](./B06/EVIDENCE.json)
(107 lead dispositions, 79 live fetches plus 9 route probes; identical NCI pointer
boilerplate, NHS signposting template, zero MedlinePlus/Te Aho side-effect content; five
thin near-misses read in full and excluded).

Consequences: keeping the standard leaves launch side-effect coverage at the accepted rows
plus OD-01 candidates, with 19 documented gaps. Allowing the rule would need per-cell
general-scope labeling plus a penetration review of each companion, and would still leave
disease-specific depth missing.

## OD-04: General-to-supportive equivalence rule (G-SUP-CORE plus G-SUP-B)

Affected IDs (19 requests): RET-009, RET-011, RET-012, RET-015, RET-017, RET-019, RET-021,
RET-023, RET-025, RET-027, RET-029, RET-033, RET-035, RET-036, RET-040, RET-042, SUP-016,
SUP-020, SUP-022.

Plain-language choice: allow general coping or ostomy text to companion disease supportive
cells with explicit general-scope labels; or keep the disease-specific practical standard
so the 19 cells stay Insufficient pending future disease-specific publication. This groups
the identical B04 and B05 question once.

Recommendation: keep the disease-specific standard for launch. The shared NCI coping hub is
a general link directory, NHS support pages are signposting templates where they exist at
all, and the accepted general palliative passage already carries its explicit general-only
label. The same misattribution concern as OD-03 applies.

Evidence: [B04 results](./B04/RESULTS.md) pattern section and [B04 evidence](./B04/EVIDENCE.json)
(95 lead dispositions); [B05 results](./B05/RESULTS.md) and [B05 evidence](./B05/EVIDENCE.json)
(24 lead dispositions; stomach coping page byte-stable against all five retained passages,
closed checks, nothing re-saved).

Consequences: keeping the standard leaves supportive coverage at the accepted rows plus
OD-01 candidates, with 19 documented gaps gated on future source publication. Allowing the
rule would need the same labeling and review work as OD-03 and would still leave
disease-specific depth missing.

## Explicitly not questions

Real conflicts with settled decisions: none found across all 11 reports. Every boundary
(childhood, subtype, entity, jurisdiction, general-only labels) was preserved as recorded;
index flag gaps and routing notes were handled on body evidence without changing any index.

New rights exceptions or source families: none. All 32 candidates come from
already-approved families (NCI, NHS unchanged-copy, MedlinePlus own summaries). WHO,
Te Aho, and MedlinePlus encyclopedia observations resulted in exclusions, not grants.

Scope trade-offs beyond OD-02/OD-03/OD-04: none. Launch-necessary expansion: none proposed;
zero new retrieval requests were proposed by any batch, all 44 open and 30 narrowed
conditional cells sit outside the agreed launch offer as honest permissible gaps, and the
10 stored-or-pending conditional cells resolve without stored-content risk (9 Supported;
thyroid prevention pending resolves toward unavailability).

Outcomes, not questions: NHS 404s and redirects, missing NHS support subpages, childhood
leads not fetched per boundary, NCI pointer boilerplate, thin or off-topic passages
excluded after full reads, byte-stable closed checks, and stale review dates observed but
not used as evidence. Each is recorded in the ledger with its next action.

## Preserved untouched

128 original accepted reviews, 29 confirmed replacements, 8 archive checks, 5 primary
switches, all companions and limits, batch-01 owner-approved candidates, both publication
holds (C07-R05, C22-R03), the C18-R05 pairing, the 5 satisfied SUPs (001/005/006/008/017),
planning files, original reports, retained corpus evidence, code, permissions, deployments,
and task statuses. NHS stays optional. This synthesis wrote only this file, its JSON twin,
and the ledger.

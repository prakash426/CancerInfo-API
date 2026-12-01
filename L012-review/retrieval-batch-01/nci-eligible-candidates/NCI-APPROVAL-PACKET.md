# NCI approval packet: four eligible candidates (RET-003, RET-031, RET-004, RET-032)

Date: 2026-11-21. Machine readable twin: [packet JSON](./NCI-APPROVAL-PACKET.json).
Scope: the four NCI candidates only, mapped to three source URLs (RET-003-C01 and RET-004-C01 share the adult brain PDQ page; each excerpt assessed separately). Owner approval is now recorded below for the four exact eligible hashes and proposed uses. Local candidate import and publication checks passed; this is not a deployment or frozen-corpus activation.
Rights references below are previously checked (2026-11-21), not newly verified in this preparation.

## Candidates

### RET-003-C01, adult brain/CNS diagnosis (PDQ excerpt)

Original: [passage](../passages/RET-003-C01-adult-brain-PDQ-diagnosis.txt), SHA-256 `db727304e1b6a41f46a881a07c81e813aae27f539f88ad530b9c1dcbffc22623`, 13,581 bytes. Verified before processing.
Eligible: [text](./RET-003-C01-eligible.txt), SHA-256 `80ddc6c62aee1563d197b0b85f07a308f60b5425a469ed38fe514014ca5c5dcc`, 6,938 bytes. Log: [transform log](./RET-003-C01-eligible.txt.transform.log).
Exclusions: three image asset lines with Enlarge links plus captions (CT, PET, craniotomy). Markup: 45 link spans resolved to visible text; nothing paraphrased or corrected.
Acceptance: Suitable with exact limits, intact. Limits preserved: adult, brain and spinal cord coverage, germ cell marker note, benign-likely context note, no TNM staging. No retained adult companion exists.
Proposed use: API SOURCE_CONTENT with eligible-text storage and anonymous/commercial redistribution, on NCI text reuse plus PDQ excerpt terms. Proposed third-party disposition: NOT_APPLICABLE on stated evidence, pending owner confirmation. PDQ constraint: must not read as a complete NCI PDQ summary; excerpt sentence attribution; no logo or trademark.

### RET-031-C01, penile diagnosis

Original: [passage](../passages/RET-031-C01-penile-NCI-diagnosis.txt), SHA-256 `faba2d4b49c44d9ff8c95aa7e6370b6096b6c2c0c6fae3d46ca27ff180f2c365`, 1,112 bytes. Verified before processing.
Eligible: [text](./RET-031-C01-eligible.txt), SHA-256 `6faf3b0b5febebab3a7621c4d19d83d43854b213822401d5fa97bcfec2dffd4c`, 844 bytes. Log: [transform log](./RET-031-C01-eligible.txt.transform.log).
Exclusions: none (no image, video, logo, or trademark material in the passage). Markup: 5 link spans resolved to visible text.
Acceptance: Suitable with exact limits, intact. Limits preserved: adult, penile scope, epithelial histology, concise list. Retained second-opinion entry unchanged.
Proposed use and third-party disposition: as above, on NCI text reuse terms. No PDQ conditions attach.

### RET-004-C01, adult brain/CNS treatment (PDQ excerpt)

Original: [passage](../passages/RET-004-C01-adult-brain-PDQ-treatment-overview.txt), SHA-256 `16e7908b955030301e8c0d9771e4a1572f627334994f777b24b1f4438fbb6266`, 15,376 bytes. Verified before processing.
Eligible: [text](./RET-004-C01-eligible.txt), SHA-256 `025d9b33dea89ecd16729204522e8817bf32081885b656ed46cfb382e5cd3436`, 6,697 bytes. Log: [transform log](./RET-004-C01-eligible.txt.transform.log).
Exclusions: radiation image asset line with Enlarge link plus caption; the embedded-video reference sentence (video unretrieved and unlicensed; no clinical instruction lost). Markup: 61 link spans resolved to visible text.
Acceptance: Suitable with exact limits, intact. Limits preserved: general adult overview, brain and spinal cord coverage, surveillance and bevacizumab bounds, investigational therapies outside, subtype detail with retained companions. Retained by-type companions unchanged.
Proposed use, third-party disposition, and PDQ constraints: as RET-003-C01, scoped to this treatment excerpt.

### RET-032-C01, penile treatment

Original: [passage](../passages/RET-032-C01-penile-NCI-treatment.txt), SHA-256 `61babbfaf1924566ec1d0a1d992041512061435fac538e3cdfe6ebb8758754eb`, 5,914 bytes. Verified before processing.
Eligible: [text](./RET-032-C01-eligible.txt), SHA-256 `5dbd24e1580be5993512f91885c06d9b2ce394dd14ae26c1b59724b9c55123a4`, 3,553 bytes. Log: [transform log](./RET-032-C01-eligible.txt.transform.log).
Exclusions: Mohs image asset line with Enlarge link, caption paragraph, and Terese Winslow credit line (third-party; stays excluded). Markup: 27 link spans resolved to visible text.
Acceptance: Suitable with exact limits, intact. Limits preserved: adult, penile scope, epithelial histology, stage and setting bounds, US context. Retained palliative and creams entries unchanged.
Flag: line 11 renders as `**Cryosurgery****:**` because the source wrote `[**Cryosurgery**](target)**:**`. Wording preserved exactly; nothing corrected. Owner decides: keep exact or normalize with a fresh hash. Not a blocker.
Proposed use and third-party disposition: as above, on NCI text reuse terms. No PDQ conditions attach.

## Rights references (previously checked)

NCI Reuse of NCI Information (page reviewed March 12, 2025; checked 2026-11-21): Reuse of Text (free of copyright unless otherwise indicated; credit plus original-title link; no commercial distinction); Reuse of Graphics (private-credited graphics need creator permission); Logo and PDQ Trademark (wholly unchanged reproductions only).
PDQ Permission to Use This Summary on the source page (page updated October 14, 2026; checked 2026-11-21): free as text; excerpt sentence form allowed; must not identify an excerpt as an NCI PDQ summary; images permission-gated.
Proposed attribution per candidate uses its original product title with a source link; exact strings and placement are pending owner approval and implementation.

## Owner decision list (plain language)

Content and use decisions for the owner:
1. Approve each eligible text as the exact publishable form, or direct edits (which need a fresh hashed version).
2. Approve the proposed use for each: API content, storing the eligible text, and sharing it with all API users including commercial ones.
3. Confirm each proposed third-party finding of none-applicable on the stated evidence, or set an alternative with reasons.
4. Confirm the two PDQ excerpts are labeled so they cannot read as complete NCI PDQ summaries.
5. Decide the Cryosurgery punctuation artifact: keep it exact or normalize it with a new hash.

Technical work still pending: attribution strings, working source links, scope labels, and provenance display; eligible-hash import checks; excerpt update handling; then the standard publication gates, which alone decide promotion.

## NHS note

RET-032-C02 stays an unchanged optional alternative outside this preparation. No NHS eligible version was made, its conditions were not reopened, and it does not block these NCI candidates. Prior approvals, companions, limits, and publication holds are preserved.

## Owner approval recorded

Owner: Jaya Prakash Merepala. Recorded UTC: 2026-11-22T04:52:44. Owner statement: "I have reviewed them and I approve from my side." The four exact eligible hashes and proposed use decisions are approved, including third-party findings and PDQ framing. Keep the existing Cryosurgery formatting unchanged. Earlier Pending language is the historical preparation state, superseded by this record; it is not a new request for approval. Implementation and publication results are recorded separately in the implementation folder. No deployment is approved by this record.

## Local implementation completed

Owner decisions above are settled, including keeping the Cryosurgery formatting exactly as approved. Attribution, source links, scope labels, immutable hash checks and review-deadline withholding are implemented and verified on the isolated candidate. See `../implementation/PUBLICATION-GATES.json` and `../implementation/API-RESPONSE-SAMPLES.json`. Earlier lists describe preparation-stage requirements, not outstanding owner questions. Original evidence and eligible text files remain unchanged. Production activation is a separate operation, not implied here.

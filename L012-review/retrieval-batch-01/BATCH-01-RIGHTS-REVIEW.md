# Batch 01 exact-use rights review (RET-003, RET-031, RET-004, RET-032)

Date: 2026-11-21. All official terms pages checked 2026-11-21. Rights-page retrieval only; no additional cancer-content retrieval.
Evidence under review: [evidence JSON](./BATCH-01-EVIDENCE.json), five passage files in [passages](./passages). Passages were not edited for this review.
This review grants no permissions, reopens no settled approval, and marks no candidate publication-ready.

Conventions: [Verified] states terms text observed on an official page or text recorded in a project decision. [Interpretation] states reasoning applied to the assessed use. Interpretations are not grants.

## Assessed use and project framework (all candidates)

Intended use assessed: serving verbatim source-text excerpts (SOURCE_CONTENT) through the CancerInfo API, including anonymous and commercial distribution, with attribution and linking carried in response provenance.
[Verified] Project fail-closed rules (CIAPI-L004): source-level approval never confers document eligibility; every document needs its own recorded review with reviewer, date, permissible use, redistribution permissions, attribution, and a resolved third-party decision. SOURCE_CONTENT additionally needs explicit content-type approval and full-text-storage permission. Commercial delivery needs commercial_redistribution_allowed true.
[Verified] None of the four batch-01 source URLs appears in policies or the rights inventory; no existing per-document approval covers any candidate. Prior decisions supply the routes and gates only: NCI text route with asset exclusion and component verification, PDQ conditions, and the NHS unchanged-copy route with dated attribution and service-level OGL notice, England scope, no adapted NHS content, notices carried through, and no specific charge for NHS content.

## Official terms consulted

NCI: Reuse of NCI Information, https://www.cancer.gov/policies/copyright-reuse (page reviewed March 12, 2025; checked 2026-11-21). Relevant sections: Reuse of Text; Reuse of Graphics; Reuse of NCI Logo and PDQ Trademark; Reuse of Patient Education Publications.
PDQ: Permission to Use This Summary, on the Adult Central Nervous System Tumors Treatment PDQ patient page itself (page updated October 14, 2026; checked 2026-11-21).
NHS: Terms and conditions sections 1.4 and 3.1 to 3.12, https://www.nhs.uk/our-policies/terms-and-conditions/ (checked 2026-11-21); Content not covered by standard terms, https://www.nhs.uk/our-policies/terms-and-conditions/content-not-licensed-for-re-use/ (page reviewed April 17, 2024; checked 2026-11-21). OGL v3.0 incorporated by reference per NHS term 3.3; not re-read this session (project November 2 review stands).

## RET-003-C01 (NCI PDQ diagnosis excerpt)

Intended use assessed and applicable existing decision: verbatim PDQ text excerpt served via API including commercial use. Applicable decisions: L004 NCI doctrine (PDQ text usable but editorial-board content; audit each URL for third-party extracts), November 2 release (NCI text cleared only for bound URLs; unrelated same-publisher URLs still fail), batch plan route US01/US02 (text candidate; exclude assets and third-party content; verify extracted components). No per-document approval exists for this URL.
Official terms URL, section, checked date: NCI reuse page, Reuse of Text and PDQ Trademark sections, checked 2026-11-21; PDQ Permission section on the source page, checked 2026-11-21.
Supported use, conditions, excluded components: [Verified] NCI text is free of copyright unless otherwise indicated and may be reused without permission; credit NCI; digital reproduction links the original product by its title. No commercial distinction is stated. [Verified] PDQ documents may be used freely as text with an excerpt sentence form allowed; the excerpt must not be identified as an NCI PDQ summary (whole-summary show plus regular update required for that); PDQ trademark and NCI logo only in wholly unchanged reproductions. [Verified] PDQ images are permission-gated to PDQ-summary context. Excluded from any eligible text version: the three image asset lines with Enlarge links and their captions, and any logo or trademark use. The dictionary popup link markup needs a defined plain-text or linked form.
Verdict: Conditional.
Missing owner decision or permission evidence: owner document-level review (reviewer, date, permissible use covering commercial API SOURCE_CONTENT, redistribution and full-text-storage flags, attribution text and link implementation); a separately built eligible text version with exact boundaries (drop image lines and captions; resolve markup) plus new review hashes; third-party decision of NOT_APPLICABLE with evidence notes (no contrary copyright indication was observed in the passage, but only the owner review can resolve this); PDQ-identification avoidance in API labels; update handling for the excerpt.

## RET-031-C01 (NCI diagnosis excerpt)

Intended use assessed and applicable existing decision: verbatim NCI page-text excerpt served via API including commercial use. Applicable decisions: same NCI route as above; this is a standard NCI product page, not a PDQ summary, so PDQ identification conditions do not attach. No per-document approval exists for this URL.
Official terms URL, section, checked date: NCI reuse page, Reuse of Text section, checked 2026-11-21.
Supported use, conditions, excluded components: [Verified] same text reuse position as above: free of copyright unless otherwise indicated, credit plus original-title link for digital use, no commercial distinction. No image, video, logo, or trademark material sits inside this passage, so nothing is excluded except page chrome already outside the locator. The dictionary link markup needs a defined plain-text or linked form in the eligible version.
Verdict: Conditional.
Missing owner decision or permission evidence: owner document-level review with the same fields as RET-003-C01; eligible text version with markup resolution plus review hashes; third-party NOT_APPLICABLE resolution with evidence notes; attribution and link implementation.

## RET-004-C01 (NCI PDQ treatment overview excerpt)

Intended use assessed and applicable existing decision: verbatim PDQ text excerpt served via API including commercial use. Applicable decisions: same PDQ route and release binding as RET-003-C01; shared source page, separate use assessed here. No per-document approval exists for this URL.
Official terms URL, section, checked date: NCI reuse page, Reuse of Text and PDQ Trademark sections, checked 2026-11-21; PDQ Permission section on the source page, checked 2026-11-21.
Supported use, conditions, excluded components: [Verified] same PDQ text position as RET-003-C01, including the excerpt sentence form and the bar on identifying the excerpt as an NCI PDQ summary. Excluded from any eligible text version: the external-beam radiation image asset line with Enlarge link and its caption; the embedded-video reference sentence (video content was not retrieved and is unlicensed for this use); any logo or trademark use. Drug-name lists are factual text within the passage; [Interpretation] they raise no separate text-use issue but stay inside the owner review boundary. Dictionary and drug link markup needs a defined form.
Verdict: Conditional.
Missing owner decision or permission evidence: owner document-level review with the same fields as RET-003-C01, scoped to this treatment-overview excerpt; eligible text version with the video sentence, image lines, caption, and markup resolved, plus review hashes; third-party NOT_APPLICABLE resolution with evidence notes; attribution and link implementation; PDQ-identification avoidance in labels.

## RET-032-C01 (NCI penile treatment excerpt)

Intended use assessed and applicable existing decision: verbatim NCI page-text excerpt served via API including commercial use. Applicable decisions: same NCI route as RET-031-C01, plus the plan note that prior specified NCI-authored text use approval is retained while extraction and category checks stay pending. No per-document approval exists for this URL.
Official terms URL, section, checked date: NCI reuse page, Reuse of Text and Reuse of Graphics sections, checked 2026-11-21.
Supported use, conditions, excluded components: [Verified] text free of copyright unless otherwise indicated, credit plus original-title link, no commercial distinction. [Verified] graphics credited to private creators need the creator's permission; NCI does not grant it. Excluded from any eligible text version: the Mohs image asset line with Enlarge link, its caption, and the Terese Winslow credit line. Contacting the creator is out of scope, so this material stays excluded. Dictionary and topic link markup needs a defined form.
Verdict: Conditional.
Missing owner decision or permission evidence: owner document-level review with the same fields as RET-031-C01; eligible text version with image lines, caption, and credit removed and markup resolved, plus review hashes; third-party NOT_APPLICABLE resolution with evidence notes covering the remaining text; attribution and link implementation.

## RET-032-C02 (NHS penile treatment excerpt)

Intended use assessed and applicable existing decision: verbatim unchanged NHS clinical excerpt served via API including commercial use. Applicable decisions: NHS unchanged-copy route under terms section 3.6(a) per the NHS/CDC publication decision (17 excerpts cleared; penile is not among them, verified by search); no adapted NHS content or NHS-derived consensus approved; notices carried to presentation; no specific charge for NHS content; England scope. No per-document approval exists for this URL.
Official terms URL, section, checked date: NHS terms sections 1.4, 3.3 to 3.12, checked 2026-11-21; exclusions page, checked 2026-11-21.
Supported use, conditions, excluded components: [Verified] NHS Website Content may be copied and used for any purpose including commercially where not excluded, provided terms and OGL are followed (3.3, 3.4). [Verified] the penile treatment page is not on the excluded-websites list and no penile-specific refresh rule exists; standard refresh applies. [Verified] unchanged-copy route 3.6(a) requires per-instance attribution (Information from the NHS website, with as-at date unless refreshed at least every 7 days), a clear distinction between NHS and other content, a link back to the source page where a functional link is possible, and a prominent service-level OGL v3.0 statement with link. [Verified] no specific charge for NHS content (3.10), no endorsement suggestion (3.11), England scope (1.4), and third-party content excluded (3.5). Excluded from any eligible text version: the three Find out more charity link blocks (Macmillan, Cancer Research UK targets are third-party and were not retrieved). No NHS images sit in the passage.
Verdict: Conditional.
Missing owner decision or permission evidence: owner document-level review with the same rights fields as the NCI candidates, plus the NHS-specific determinations: confirmation that serving this excerpt with retained headings and setting bounds qualifies under 3.6(a) unchanged copy rather than 3.6(b) adaptation (taking wording out of important context counts as adaptation, so this is an owner/legal judgment, not granted here); the eligible version boundary (drop charity blocks; resolve processed-text markup without changing meaning) with review hashes; refresh-or-date mechanism; per-instance attribution, source link, and service-level notice implementation; no-charge compliance; England scoping in labels. [Interpretation] markup normalization that preserves wording and meaning reads as compatible with unchanged copy, but only the owner review can settle it.

## Cross-candidate notes

Commercial versus noncommercial: [Verified] neither NCI text reuse nor NHS terms 3.3 to 3.4 bars commercial use; no WHO or other noncommercial-only material is involved in these five candidates. Project commercial flags still need explicit owner settings per document.
Attribution and linking: every candidate needs implemented credit plus a working original-title or source-page link before any publication step; footer text alone does not satisfy this.
Third-party posture: all image assets, captions tied to them, the Winslow credit, the video reference, and the charity link blocks are excluded from eligible use; contacting rights holders was out of scope and was not done.
Eligible versions: none created. Each candidate above names the exact drop-or-resolve boundaries and the future action is an owner review producing a new hashed version under the existing release procedure.

## Remaining actions

Owner document-level reviews for all four source URLs with named reviewer, date, permissible use, redistribution and storage flags, attribution, and third-party resolutions. Five eligible text versions built to the stated boundaries with fresh review hashes. Attribution, linking, notice, refresh-or-date, no-charge, and England-scope implementations verified. Then the standard publication gates decide; nothing here advances corpus promotion.

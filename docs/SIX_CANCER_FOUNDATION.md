# Option B | Six-cancer foundation and joint discovery review

Owner approval 2026-12-22. This supersedes older planning targets for the first expansion. No release, new content clearance or merge approval is implied. Scope is ovarian, breast, colorectal, lung, prostate and liver. Preserve unrelated existing records, the directory, restricted-access behavior and L034 closure. Comparisons, clinical trial matching, wider profiles and autonomous publication stay out of scope.

## Baseline and exit criteria

[Matrix](L028_L012_staging_2026-12-22.csv) from PR #38 at 2b1c06d5b43a7351ffe79b4955058d2a379c2f16. SHA-256 b1fca1740e2f152ea8a10a5e7a560620d548ccf315956ce029af32632551904d. Use PR #39 at 540c5c5e0712e0b504b1a0317e7bfbace336f6b2 in a separate checkout with python -m scripts.profile_gaps ABSOLUTE_MATRIX_PATH. No need to merge or copy its code. Group by cancer and canonical category across country/source rows for presence. Retain country and source breakdowns for review. Symptoms OR signs and prognosis OR survival each count once per profile.

| Cancer | Default records | Projected NC | Default categories | Absent core | Conditional gaps |
|---|---:|---:|---:|---|---|
| Ovarian | 251 | 251 | 27 | Supportive care | None structurally |
| Breast | 6 | 7 | 6 | Diagnosis, staging, supportive care, side effects | Prevention, prognosis/survival, follow-up |
| Colorectal | 4 | 4 | 4 | Diagnosis, staging, treatment, supportive care, side effects | Prevention, prognosis/survival, follow-up |
| Lung | 4 | 4 | 4 | Diagnosis, staging, treatment, supportive care, side effects | Screening, prevention, prognosis/survival, follow-up |
| Prostate | 2 | 2 | 2 | Risk factors, diagnosis, staging, treatment, supportive care, side effects | Screening, prevention, prognosis/survival, follow-up |
| Liver | 1 | 1 | 1 | Overview, symptoms/signs, risk factors, diagnosis, staging, treatment, supportive care, side effects | Screening, prognosis/survival, follow-up |

Six targets have 268 observed vs 269 projected records. The extra breast screening record adds no new category. Both scopes have 19/48 core slots populated and 7/24 conditional slots populated. The 29 + 17 gaps are topic slots, never a quota of new records. Whole directory figures remain 277 observed vs 281 projected. No projection counts as gateway verification.

- L028 requires every core topic above to have useful, correctly scoped and reviewed content. Require applicable screening and prevention or an approved clinical rationale for nonapplicability. Require prognosis/survival and follow-up where supported with date and jurisdiction, otherwise document explicit gaps. Inspect existing content too. Never count a bare link, generic text, statistics or a neighboring category as a substitute.
- Require claim-level resolvable identity, source, upstream attribution, dated retrieval and verification, actual publisher date if known, content hash, reviewer, allowed use and exact output decision. Preserve unknown dates. Review clinical accuracy, consistency and consensus/corroboration separately. No individualized advice or dosage. Agent agreement cannot replace necessary clinical, owner or rights approval.
- Rebuild counts from a versioned manifest and checksum. Show scope, jurisdiction, category and citing sources. Final L012 follows L028. Preserve open gateway reconciliation, IARC inventory and L014 latency follow-up. Keep both tasks open until all required evidence passes.

## Discovery ledger and independent review

[Batch 01](SIX_CANCER_DISCOVERY.csv) records public pages inspected by Codex, US NCI, in English. These are discovery notes from rendered pages, not frozen source copies. Dates are publisher labels where seen. A blank is unknown. The six hubs are routing only. The nine detail pages are a first sample, not a complete inventory. Do not infer clearance for linked pages. Keep a separate row per new URL, including exclusions, redirects and failed access. Preserve prior versions and reasons for changes. No raw copyrighted material, credentials, personal data or private exports in Git.

1. Codex records URL, title, cancer, candidate sections and gaps, exclusions, publisher dates, policy evidence and provisional rights assessment. For a new publisher record jurisdiction, language and owner too. INDEX_ONLY means no claim extraction. TEXT_CANDIDATE means possibly reusable NCI-authored prose subject to exceptions. MIXED means separately credited or externally controlled elements require explicit separation. All statuses are HOLD for both uses.
2. Muse independently opens each original and its policy for manual review. Record own heading inventory before comparing. Return per-ID observed sections, additions, omissions, accidental inclusions, upstream rights, dates, policy links, review time and verdict AGREE, DIFFER or UNVERIFIABLE. Include relevant omitted links as new pending IDs. Log disagreements explicitly. Keep a review trail tied to the ledger revision. No blanket approvals.
3. Codex compares evidence and reconciles discrepancies. Both must confirm the same version, exact boundaries, exclusions, attribution, upstream terms and scope. Changed pages, new links, missing evidence or disagreement remain held for targeted review. New Muse discoveries require reciprocal Codex review. Preserve stable page identity and version evidence. Recheck content hash at acquisition and invalidate stale decisions. Never invent a hash from a browser excerpt.
4. Only after both agree, assess permission for processing and for each output/use separately under the existing rights controls. Record evidence, reviewer, time, policy version, restrictions and explicit decisions. A double confirmation alone grants nothing. Before approval, allow only public discovery inspection and synthetic fixture work. No candidate extraction job, transformation, storage of source content, import or publication. Withhold uncertain material. Recheck final extracted sections against agreed boundaries before any staging package.

## Source rules

- [NCI reuse](https://www.cancer.gov/policies/copyright-reuse) generally permits credited NCI text unless otherwise indicated. Use original title, source and direct link. Inspect local notices, credits, borrowed classifications, quotations and third-party works. Exclude graphics, captions and branding for this text-only project. Never present modified text as official PDQ. Do not inherit permissions from a hub. Check [robots](https://www.cancer.gov/robots.txt), current access terms and rate limits before any approved automation. Robots directives do not establish copyright permission.
- CDC or other government pages may fill verified gaps only after separate page and upstream reviews. [WHO policy](https://www.who.int/about/policies/publishing/copyright) and existing project decisions remain in force. Preserve four individually approved restricted records and existing subscriber/key isolation. No additional WHO clearance. Keep all 24 IARC holds, link-only rules and exclusions intact. No rewording or key-based bypass.
- Keep unknown or ambiguous rights, missing source identity, changed approved content and unresolved third-party elements quarantined. If separation is unsupported, hold the document. Never grant access from source-level labels, domain, model output or a free endpoint.

## Work sequence and ownership

1. H011 foundation. Codex owns baseline, source rules, ledger and acceptance. Muse owns isolated candidate tooling and independent discovery checks. Work can overlap on synthetic fixtures only.
2. Discovery continues by URL batch. Codex identifies and logs pages, Muse checks them, Codex reconciles. Start ovarian for preservation and liver for mixed scope. Complete breast, colorectal, lung and prostate. Use eligible alternatives only for demonstrated gaps.
3. H012 after joint review and processing decisions. Muse prepares reproducible, offline candidate packages for approved pilot sections. Codex verifies category, completeness, rights, editorial quality and duplicates. Apply the same checks to the remaining four after pilot acceptance.
4. H013 after explicit staging approval. Muse provides manifest, dry run, before/after counts, idempotence and rollback. Codex verifies eligible and withheld records across both access scopes, including gateway, search, citations, versions, sections, metrics and coverage. Never touch production.
5. H014 after evidence review. Codex reconciles L028/L012, documentation and launch recommendation. Muse supplies regression evidence and fixes confirmed defects. Owner controls merges, deployment and launch. No automatic phase advance. One consolidated review per batch, reopen only concrete blockers or changed evidence. The earlier 40–68 combined hours was preliminary and excludes external waits. Re-estimate from pilot results.

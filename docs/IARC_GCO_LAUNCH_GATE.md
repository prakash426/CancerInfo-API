# IARC / GCO publication exclusion — blocking launch gate

Status: OPEN — release blocker. Added 2026-12-16 on owner instruction. Must pass before merging the release to main or publishing the RapidAPI listing.

## Permission evidence

Owner supplied a screenshot of the IARC Publications Team reply from Sylvia Lesage, dated November 2, 2026, responding to the October 31 request for structured reuse of IARC website material and Global Cancer Observatory (GCO/GLOBOCAN) indicators in CancerInfo API. The reply declined authorization in the described API context and expressly allowed direct linking. Retain the original correspondence privately; do not commit the email or personal contact details. WHO's separate permission is not an IARC grant.

Operational decision: LINK_ONLY for this scope; no commercial or noncommercial delivery of IARC/GCO-derived material. These are policy labels, not claims about existing database enum values. The correspondence does not settle internal storage or independent third-party licensing rights. Do not delete research data or assume permission to retain it; review separately.

## Acceptance checklist

- [ ] Inventory source registry, source documents, citations, content records, consensus, versions, statistics and ingestion configurations for IARC/GCO/GLOBOCAN, including aliases, domains, mirrors and indirect upstream provenance. Record counts and IDs privately; do not rely only on source names.
- [ ] Verify actual rights fields and publication predicates deny delivery in BOTH COMMERCIAL and NONCOMMERCIAL scope; resolve mixed-source evidence conservatively. If remediation is needed, use a separately reviewed, non-destructive change and regression tests.
- [ ] Test staging Search, Facts (known affected IDs if present), cancer/category/sections, sources, versions, coverage and other public routes that can expose affected content or derived data. Verify no restricted text, excerpts, summaries, statistical indicators, consensus or historical payloads escape. Direct links may remain only where no unauthorized material is delivered. Include positive NCI and approved WHO controls.
- [ ] Check default/direct origin, ordinary RapidAPI subscriber and authorized noncommercial subscriber. Verify pagination, counts, attribution and cache behavior. Test ingestion/refresh cannot silently re-enable excluded content.
- [ ] Review public portal, README, OpenAPI examples, RapidAPI catalog and published coverage claims for IARC-derived material or unsupported claims. Reconcile source rights register and consumer terms; preserve original evidence privately.
- [ ] Record audited candidate and deployed SHA, database snapshot identity, test cases, redacted outputs, timestamps, outstanding exceptions and owner approval. No unresolved exposure or ambiguous provenance may pass the gate.

The [December 21 staging verification](WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md#december-21-staging-verification) confirms 24 IARC holds and two direct-origin controls. Wider checks remain open. Do not merge to main, deploy production, publish the listing or close launch acceptance until this gate is passed. 

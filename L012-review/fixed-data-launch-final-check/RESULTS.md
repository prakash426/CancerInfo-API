# Fixed-data launch final check, 23 November 2026

Scope: existing committed corpus only. No code, corpus, permission, deployment, or task-status changes. All writes are new files in this folder.

## Competitor comparison

Evidence: [COMPETITOR-EVIDENCE.json](./COMPETITOR-EVIDENCE.json). Listings render client-side only, so facts below come from server-delivered embedded listing data checked 23 November 2026. Zero authenticated calls: top250Drugs has no free tier and no existing access exists for either API.

| | top250Drugs | Cancer Data | CancerInfo (ours) |
|---|---|---|---|
| Provides | Drug info, 12 classes | ZIP cancer statistics | Reference + stats, 6 cancers |
| Audience | Pharmacy (inferred) | Researchers, policy | Developers, researchers |
| Endpoints | 13 GET routes | 12 GET routes | 15 public routes |
| Free tier | None seen | $0, 50k/mo | $0, 1k/mo |
| Paid from | $10/mo | $5/mo | None stated |
| Dataset size | Unknown | Unknown | 264 records, verified |

Cancer Data is geographically scoped statistics with geometry endpoints, not patient-facing reference content, so only marketplace mechanics transfer. Design ideas taken: per-topic route granularity, generous free trial quota, and honest coverage disclosure (neither competitor states dataset size or freshness, which is our differentiator). Avoid their defects: route typos in public names and a dead documentation link.

## Live smoke results (8 of 12 calls used)

Evidence: [LIVE-SMOKE.json](./LIVE-SMOKE.json), [LIVE-SMOKE-EXTRA.json](./LIVE-SMOKE-EXTRA.json). Readiness 200 after the accepted 28s wake-up; coverage 200 with exactly the baseline (25 cancers, 264 records, ovarian 251, breast 4, colorectal 3, lung 2, prostate 2, pancreatic 2, 19 empty). Ovarian, breast, and bladder responses match the documented contract including provenance, attribution, reuse conditions, disclaimer, and pagination; empty coverage renders honestly with zero records. Invalid slug returns clean 404 `CANCER_NOT_FOUND`. No WHO content in any commercial response; headers confirm COMMERCIAL use with no-store caching. Approved-noncommercial positive test stays unverified (no authorized key exists).

## Verified versus unknown

Verified now: counts above, contract shapes, error shape, WHO absence in sampled responses, both competitors' routes and pricing, our listing URL resolving to API-not-found (consistent with its documented private-draft state). Unknown: competitor record counts, fields, freshness, and attribution; full Neon private-table parity (unchanged from prior check); marketplace gateway behavior.

## Description check

No misleading coverage claim found in the OpenAPI description, README, listing guide, or usage doc; the OpenAPI text also carries NHS/CDC notices and a medical disclaimer. Two gaps: no public text states the ovarian-heavy, six-cancer scope, and the usage doc links a Pricing tab whose listing is not publicly visible yet. Draft v1 wording: source-attributed ovarian cancer reference and statistics with introductory content for breast, colorectal, lung, prostate, and pancreatic cancers (264 records; 19 registered cancers currently empty), plus coverage-by-category disclosure. Do not imply 25 full profiles or WHO rights via subscription.

## Next actions (three)

1. Publish the honest v1 description with per-cancer counts before any marketplace submission.
2. Verify the actual marketplace gateway, key behavior, rate limits, and error surfacing in the provider dashboard.
3. Keep latency visible to consumers: coverage answers in ~18s warm even after wake-up, so document expected timing or fix serving before promotion.

## Skipped and why

Competitor live calls (no free access without an account; key creation prohibited). Noncommercial positive test (no authorized key). Load, timing, and wake-up investigation (accepted delay; explicitly out of scope). Full Neon parity (no database connection configured).

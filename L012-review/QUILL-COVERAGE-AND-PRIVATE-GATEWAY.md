# Quill hand-off: coverage wording and private RapidAPI verification

Prepare one reviewable launch packet. Draft wording and perform read-only checks only. Do not edit existing project files, code, data, permissions, deployments, pricing, gateway settings, keys or task statuses. Do not publish or subscribe. New report files are the only authorized writes.

## Inputs

- `/Users/prakash/VS Code/CancerInfo-API/L012-review/ACTIVE-LAUNCH-SCOPE.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/fixed-data-launch-final-check/RESULTS.md`
- Evidence JSON files beside that report.
- Existing README, public API contract, usage documentation and RapidAPI listing guide in `/Users/prakash/VS Code/CancerInfo-API`.

Settled: launch uses existing committed/live data only. Preserve D1, accepted limits and publication holds. No new retrieval, imports or repeated content review. Render inactivity wake-up delay is accepted; do not reopen performance investigation.

## A. Draft honest coverage disclosure

Provide copy-ready short listing text, a README/usage paragraph, and a per-cancer table. Identify proposed insertion locations without changing them. Baseline verified 23 November 2026: 264 commercial records; ovarian 251, breast 4, colorectal 3, lung 2, prostate 2, pancreatic 2. Twenty-five cancers are registered, six commercially populated and nineteen empty. Registration is not populated coverage. Record counts are not guarantees of complete topic coverage or unique clinical facts.

Describe ovarian-heavy reference/statistics coverage and introductory coverage for the other five. Include source attribution, coverage endpoint, informational-only boundary, and that WHO inclusion requires separately approved use, not merely a marketplace subscription. Draft an accurate link/availability note for the private listing. Do not claim future additions already exist.

## B. Verify the existing private gateway and authentication

Use the already signed-in provider dashboard and existing authorized access. Identify the correct private CancerInfo draft from dashboard evidence; public API-not-found alone proves neither its configuration nor its health. Do not change visibility, settings, keys, plans, quotas, subscriptions or terms acceptance. Mask all credentials, including screenshots and saved response data.

Read and record actual upstream base URL, endpoint/schema import, path rewriting, gateway authentication mode, upstream authentication/header forwarding, configured plans/quotas/rate limits, and any existing gateway-origin protection. Distinguish configured values from behavior tested. RapidAPI consumer `X-RapidAPI-Key`, gateway-origin verification credentials, and our approved-use `X-API-Key` serve different purposes; do not assume one grants another's access.

If the private draft has an existing authorized no-cost test facility, make at most eight read-only gateway calls total: representative valid request, missing/invalid marketplace credentials, invalid cancer slug, and relevant header/publication-use checks. Use documented endpoints only. Compare response/error shapes, provenance and commercial WHO exclusion with prior direct-origin evidence. Confirm no sensitive administrative route is exposed through the imported public definition. Do not deliberately exhaust quotas, load test, or probe unrelated services. Do not generate keys or configure approved-noncommercial access. If no authorized positive noncommercial key exists, mark that test not performed.

If gateway access or tests are unavailable, record exactly what is inaccessible and complete all independent drafting/configuration review. Do not repeatedly retry or call an untested control passed. Reuse recent counts rather than restarting a full live audit.

## Deliverables and finish

Save separately under `/Users/prakash/VS Code/CancerInfo-API/L012-review/coverage-and-private-gateway/`:

- `COVERAGE-DISCLOSURE-DRAFT.md`: final proposed wording, counts and insertion locations.
- `GATEWAY-VERIFICATION.md`: sanitized evidence links, tested versus configuration-only versus unknown results, and any actual launch blocker with one concrete next action.

Return a short verdict. Bring only genuine new decisions or missing access to the owner. No publication, implementation, data review restart or settled approval request.

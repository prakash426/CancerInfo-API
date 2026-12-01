# Quill hand-off: bounded launch checks and competitor comparison

## Goal and settled decisions

Run one short, read-only pass to learn from two marketplace APIs and identify concrete remaining launch work for CancerInfo's existing live dataset. The owner accepts the repeatedly verified Render inactivity wake-up delay of about 25–30 seconds. Do not investigate it again or treat that known delay as a launch blocker.

The launch uses existing committed SQL/Neon content only. New passages, imports and gap-completion reviews are suspended. Preserve D1, batch-01 approvals, accepted limits, publication holds and pairing rules without re-requesting settled decisions. Do not resume historical hand-offs.

## Read these existing records first

Project root: `/Users/prakash/VS Code/CancerInfo-API`

- `/Users/prakash/VS Code/CancerInfo-API/L012-review/ACTIVE-LAUNCH-SCOPE.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/live-corpus-launch-check/RESULTS.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/live-corpus-launch-check/RAPIDAPI-DATA-SIZE-ASSESSMENT.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/live-who-filter-check/RESULTS.md`

## 1. Compare the two marketplace APIs

- top250Drugs: https://rapidapi.com/pherzerin/api/top250drugs
- Cancer Data: https://rapidapi.com/adrienpelletierlaroche/api/cancer-data

Inspect official listings and available endpoint documentation. Summarize what each provides, intended audience, fields, filters, pagination, attribution, freshness, pricing and useful design ideas for our API. Establish whether Cancer Data is geographically scoped statistics rather than patient-facing reference content before comparing it with CancerInfo.

If existing authorized access permits genuinely free calls, make at most 10 read-only calls per API: one representative sample, one list/count or pagination check, and a simple invalid-input check where practical. Do not subscribe, purchase, incur overages, accept new terms, create keys, bypass access controls or expose credentials. If calls require paid or unavailable access, stop testing that API and complete the public-documentation comparison. That is a finished comparison with an access limitation, not a reason to restart the workflow.

For data size, separate advertised counts, directly measured counts and unknowns. A name such as “top250,” endpoint count or sample response is not proof of total stored records. Record source links, access date and test evidence. Do not copy competitor datasets into our corpus.

## 2. Verify our existing live API once

Base URL: https://cancerinfo-api.onrender.com

Reuse prior evidence; make only a small read-only smoke pass, capped at 12 calls. Check readiness, public coverage, one representative ovarian response, one other populated cancer, one empty coverage case and one invalid input. Compare response fields and source links against the documented public contract. Check commercial responses do not expose WHO content, reusing the established negative-test evidence where unchanged. Never print keys or change authentication configuration.

Previous verified baseline: 25 registered cancers, six commercially populated cancers and 264 commercial records. Ovarian has 251; breast 4, colorectal 3, lung 2, prostate 2 and pancreatic 2. Treat these as a baseline to confirm, not guaranteed current counts. Do not claim full Neon/SQL parity from public endpoint checks. The positive approved-noncommercial production test remains unverified unless an already authorized configured key is available; do not create or enable one.

Wait through the accepted Render wake-up once, then test. No load testing, repeated timing investigation or new latency approval request. Report a genuine persistent failure separately from the settled inactivity behavior.

## 3. Check the launch description against actual coverage

Review existing public documentation and marketplace preparation. Identify only concrete misleading claims, broken examples, missing coverage disclosures, attribution/link defects or contract mismatches. Recommend an honest focused-v1 description: ovarian-heavy reference coverage with introductory content for five additional cancers, subject to the verified counts. Do not imply 25 fully populated profiles or that a RapidAPI subscription grants WHO rights.

Keep already identified operational gates distinct from data volume. Recommend the next highest-value release task using evidence; do not restart content review or invent a marketplace minimum dataset requirement. Draft corrections in the report only.

## Outputs and stop condition

Write new evidence and reports only under:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/fixed-data-launch-final-check/`

Create `RESULTS.md` with a compact competitor comparison, smoke results, verified versus unknown facts and no more than three prioritized next actions. Store sanitized request/response evidence separately. Link exact files and official sources. Include what was skipped and why; do not call an unperformed check passed.

Stop after this single pass. Bring the owner only a genuinely new decision or a concrete blocker with evidence. No code, existing reports, corpus, database records, permissions, deployments, subscriptions or task-status changes. Do not merge, publish, activate candidates or retrieve new cancer content. Report creation in the new output folder is the only authorized write.

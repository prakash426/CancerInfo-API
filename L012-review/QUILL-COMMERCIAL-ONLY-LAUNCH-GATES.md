# Quill hand-off: commercial-only launch gates and consumer drafts

## Objective and authority

Produce one evidence-backed readiness verdict and copy-ready coverage/consumer drafts for the existing 264-record commercial release. Verify, draft and report only. Do not publish, deploy, merge, edit code, alter corpus/database records, configure permissions or credentials, change pricing/subscriptions, or update task statuses. New reports in the output folder below are the only authorized writes. Read-only requests may incur normal ephemeral request accounting; do not reset it.

WHO access must remain disabled pending clarification under request 202610792. Do not issue or register noncommercial keys, enable WHO access, run WHO-positive access tests, or treat the email as permission. WHO's noncommercial records are outside this launch. Preserve historical D1 and batch-01 approvals without activating candidates or reopening those reviews. No retrieval, gap completion or new cancer data is authorized.

This consolidates the outstanding coverage/private-gateway hand-off for this pass. If its outputs already exist, reuse and reconcile them instead of repeating the work. Historical launch dates, schema assertions and pending lists are not current proof.

## Exact inputs

Project: `/Users/prakash/VS Code/CancerInfo-API`

- `/Users/prakash/VS Code/CancerInfo-API/L012-review/ACTIVE-LAUNCH-SCOPE.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/fixed-data-launch-final-check/RESULTS.md` and sibling evidence JSON files
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/live-corpus-launch-check/RESULTS.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/live-who-filter-check/RESULTS.md`
- `/Users/prakash/VS Code/CancerInfo-API/L012-review/QUILL-COVERAGE-AND-PRIVATE-GATEWAY.md`
- `/Users/prakash/VS Code/CancerInfo-API/docs/ACCESS_AND_USAGE.md`
- `/Users/prakash/VS Code/CancerInfo-API/docs/ADMIN_VERIFICATION_AND_RENDER_RELEASE.md`
- `/Users/prakash/VS Code/CancerInfo-API/rapidapi/RAPIDAPI_LISTING_GUIDE.md`
- README, source-specific notices and public OpenAPI/Postman artifacts within the project. Discover their exact locations rather than inventing filenames.

The optional prior-output folder is `/Users/prakash/VS Code/CancerInfo-API/L012-review/coverage-and-private-gateway/`; missing files there are not evidence of completed checks.

## 1. Establish the actual release and data boundary

Identify current deployed revision, branch/build evidence and available schema/configuration evidence without deploying or revealing secrets. Inspect existing uncommitted changes only to ensure deferred NCI candidate work is not silently included in the proposed release. Do not revert or stage anything.

Baseline: 264 commercially eligible records: ovarian 251; breast 4; colorectal 3; lung 2; prostate 2; pancreatic 2. Twenty-five registered cancers, six populated commercially, nineteen empty. Check current public coverage against that baseline. A changed count is a discrepancy to explain, not permission to repair or reapprove data. Public coverage agreement does not prove exact private Neon/SQL parity. If parity evidence is available, inspect it read-only; otherwise mark the private comparison unverified and explain its materiality.

Keep six withheld NHS documents and all candidate-only material excluded. Do not reopen accepted per-record reviews. Verify applicable commercial source notices and provenance from existing approvals, escalating only a specific contradiction or missing publication requirement.

## 2. Verify private marketplace gateway and authentication

Use the already authorized provider dashboard/session. Confirm the correct draft, visibility, upstream HTTPS URL, imported public endpoints and path mapping, authentication/header forwarding, configured quotas/rate limits, and whether administrative operations are absent from marketplace exposure. Do not confuse a public API-not-found page with proof of the private draft's state. Separate consumer RapidAPI credentials, gateway-origin credentials and our publication-use X-API-Key.

Check configured behavior and, only if existing authorized no-cost access allows it, perform bounded read-only gateway tests: valid consumer request, missing/invalid marketplace authentication, invalid cancer slug, expected errors/headers, and WHO exclusion. No subscriptions, purchases, new credentials, settings changes or deliberate quota exhaustion. Missing access is an explicit unverified gate, not a failed implementation or a reason for repeated retries.

Keep credentials out of reports, screenshots, URLs and logs. Do not reveal environment values. Inspect names/presence only where sufficient. Preserve the current WHO-disabled state and confirm anonymous/commercial calls do not expose WHO. No positive noncommercial test belongs in this release.

## 3. Check operational acceptance using existing proof

Find exact-version evidence for CI/build/boot, durable database/restart behavior, backup and successful isolated restore, rollback procedure, monitoring/alerting, admin isolation, and rate-limit/client-identity behavior. Reuse valid existing evidence. Identify which results apply to the deployed revision and which are stale or unavailable.

Do not run restores, migrations, restarts, rollback drills, credential rotations, admin mutations, load tests, alert tests that send messages, or production configuration changes. If a drill is needed, propose its smallest separately authorized execution step; do not perform it. Do not equate lack of accessible evidence with a confirmed failure.

The owner accepts Render's inactivity wake-up delay. Do not reopen it as a blocker. Record separate warm-response observations accurately, without starting a latency investigation or inventing an SLO. Across direct-origin and gateway checks, use at most 16 read-only HTTP calls total, reusing recent smoke evidence wherever sufficient. No calls to competitor APIs or new source retrieval are needed.

## 4. Draft coverage disclosure

Produce short listing copy, a README/usage paragraph and a per-cancer count table, with proposed insertion locations. State the verification date, ovarian-heavy scope, introductory coverage for the other five cancers, nineteen empty registered cancers, source citations and coverage endpoint. Record counts are not unique clinical-fact counts or evidence of complete topic coverage. Do not imply 25 complete profiles, generated medical answers, or current availability of future additions. Explicitly state WHO content/access is unavailable in this launch pending clarification.

## 5. Draft consumer terms for this release

Prepare a plain-language hosted-service terms draft for owner review, separate from the software licence. Reuse verified source conditions and current account configuration. Cover:

- Informational use only; no diagnosis, personalized advice or emergency service; preserve clinical, country, date and scope context.
- Available coverage and its limits, provenance/source links, exact attribution and source-specific reuse conditions. Commercial API access is not blanket ownership or permission to resell every source's content. Acknowledge any actual remaining restriction rather than inventing one.
- WHO exclusion and no WHO endorsement; no promise of an enabled WHO tier or automatic permission through a subscription.
- Actual subscription, quota, rate-limit and separate platform bandwidth/overage conditions, with evidence date. If configuration is inaccessible, use a clearly marked unresolved field, not guessed prices or a claim of charge-free access.
- Credential protection, acceptable use, no bypass of controls, service availability including accepted wake-up behavior, updates/deprecation, support/contact and reasonable limitation-of-liability language clearly identified as draft contractual language.
- Source-rights or service termination handling consistent with applicable terms. Do not invent retrospective deletion duties or claim API terms can grant rights held by others.

Flag only material owner/legal choices genuinely necessary to finalize terms. Do not select jurisdiction, legal entity, contact details, retention promises, refund rules or guaranteed service levels without evidence. Drafts do not constitute legal approval or publication authorization.

## Deliverables and finish

Write only under `/Users/prakash/VS Code/CancerInfo-API/L012-review/commercial-only-launch-gates/`:

1. `READINESS.md`: concise go/no-go for marketplace publication; gate table with verified pass, confirmed failure, unverified, or not applicable; exact evidence paths/links and revision/date; one smallest next action for each genuine blocker. Keep data volume separate from operational readiness.
2. `COVERAGE-DISCLOSURE-DRAFT.md`: copy-ready wording, counts and proposed insertion locations.
3. `CONSUMER-TERMS-DRAFT.md`: reviewable terms, verified source/plan references and clearly marked unresolved material fields.
4. Sanitized supporting evidence only where new verification requires it.

Stop after one pass. Summarize what is cleared, what actually blocks publication and any narrow approval/access needed next. Do not mark tasks complete, fix configuration, publish wording, change source permissions or restart content reviews. If nothing material remains except applying approved wording and making the listing public, say so explicitly, while leaving those actions for separate authorization.

# Live WHO filtering and classification audit, 23 November 2026

## Verified live

All seven read-only public checks passed: anonymous WHO category, unrecognized-key WHO category, self-declared noncommercial header, self-declared noncommercial query, WHO-filtered search, one exact WHO fact ID, and public coverage. Each remained COMMERCIAL; category/search/fact lookups withheld WHO content. Coverage returned 264 public records and 10 contributing sources. Responses carried private/no-store and Vary: X-API-Key. Evidence is in LIVE-FILTER-RESULTS.json; no real key or digest is stored there.

## Render configuration

The actual CancerInfo-API production service was inspected in the authenticated Render dashboard. Its listed variables were ADMIN_API_KEY, DATABASE_URL, ENVIRONMENT, TRUST_RENDER_CF_CONNECTING_IP and TRUSTED_PROXY_CIDRS. NONCOMMERCIAL_API_KEY_SHA256 was absent. No linked environment groups or secret files were listed. No value was revealed or copied; no edit, save, deployment or permission change was performed. RENDER-CONFIG-CHECK.json contains names and observations only.

The app defaults this allowlist to empty. An administrator key confers no publication-use approval. The inspected configuration therefore does not enable an approved noncommercial key. A successful approved-noncommercial LIVE request was not tested: there was no pre-existing approved production key available, and creating/registering one would change permissions, which was prohibited. Dashboard configuration observation is not running-process environment introspection.

## Activity history and existing-data classification

The request-level use guard was introduced in commit 3183dd6 on 2 November 2026. Owner-directed policies 0082723 and 8af54cf on 3 November recorded commercial false and noncommercial true for all 48 WHO documents and resolved the specified text-only component reviews. The private November 3 LIVE_COMMITTED report records 264 commercial and 324 noncommercial eligible records; rehearsal.json records 60 WHO noncommercial records and zero commercial WHO records. The historical positive API test used a temporary key on a restored-production rehearsal, explicitly not issued or configured in production. Render deploy history shows the reviewed WHO/noncommercial code later promoted through PR22, and the current live service contains the expected commercial guard behavior.

Current read-only LOCAL-CLASSIFICATION.json reconciles all 83 local documents: 29 approved for both uses, 48 WHO noncommercial-only and six NHS REVIEW_REQUIRED/withheld. No eligible document lacks either explicit use decision. WHO's 60 active records are approved for STRUCTURED_EXTRACTION, not arbitrary source text or every WHO output. No new source or data-classification review is needed from these findings; full private live-table parity was not re-established in this audit.

Thus classification was implemented, not overlooked in the current corpus. The operational omission is production key approval/issuance/allowlist configuration and a positive live test. The earlier implementation report explicitly left key issuance separate. Older WHO-pending passages in publication-use-policy.md describe the earlier restrictive state; docs/WHO_NONCOMMERCIAL_PUBLICATION.md and the exact November 3 policies record the later owner decisions. Consumer launch documentation should make that sequence and key requirement unambiguous.

## Remaining action, not executed

A separately authorized credential/access step must identify the approved noncommercial developer/application/use, provision its key securely, register only its digest through the existing allowlist configuration, activate it through the controlled release procedure, and test that the existing WHO records appear only for that approved use while anonymous/commercial requests remain excluded. No approval or credential creation follows from this audit. No cancer-content collection or corpus change is required.

Code, data, permissions and deployments were unchanged. Local corpus hash still matches the frozen file; live GET requests may update ordinary ephemeral request counters. Evidence files are new local audit reports only.

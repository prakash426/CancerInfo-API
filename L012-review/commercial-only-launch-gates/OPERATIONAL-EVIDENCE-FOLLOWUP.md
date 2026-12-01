# Direct operational evidence follow-up, 23 November 2026

The primary assistant performed this review directly. Only review reports and new evidence in this folder were written. No code, data, credentials, permissions, deployment, marketplace setting or task status changed. WHO remains outside the commercial release; its configuration was not altered.

## Verified evidence and corrected assertions

- The same-day Render evidence identifies deployed commit cc704d93c77ade72b2f49cc4e61bba38a75be97a. This pass did not refresh that identity from an authenticated dashboard.
- Direct git inspection at that exact commit confirms migration `alembic/versions/0006_shared_rate_limits.py` exists. `app/main.py` verifies schema at head in production startup; `app/database/migration_check.py` compares active revision with code head and physical schema; `app/core/security.py` selects PostgresRateLimiter in production and implements shared database accounting. These are verified code facts, not a current private database query.
- Consequently, the claim that live uses 0005 and lacks the rate table is unsupported. Both reports now mark current live schema unknown. A healthy production process running the identified code is evidence consistent with 0006, but not a direct current schema readback.
- Project docs and review-record searches found no dated admin rotation execution record. No secrets were retrieved or tested. Rotation remains unknown, not confirmed undone.
- Existing restore proof in `docs/ACCESS_RATE_READINESS_VALIDATION.md` covers a 347-record retained backup and migration upgrade/downgrade/reupgrade. It is useful historical proof but does not identify a recoverable backup of the current 365 stored-record database or a tested current application rollback artifact. No current backup metadata or later execution proof was located in the reviewed project files. Private off-repository evidence may exist.
- Existing docs describe monitoring delivery/ownership and live independent-client rate checks as separate work. No later execution proof was located in the reviewed files. This does not prove those controls are absent.

## Current dashboard access attempts

Chrome was detected, but native interaction twice stopped because the active browser changed under user control. Further interference with the active tabs was avoided. A separate in-app browser navigation reached the Render login screen for the known service, and RapidAPI `/provider` redirected to its login screen. No login, new terms acceptance, credential exposure or settings changes occurred. Current dashboard inspection is blocked by authenticated access, not by a demonstrated service failure.

## Actual open items, without another broad review loop

1. **Gateway acceptance:** authenticated provider access is needed to verify private draft identity, upstream mapping, imported public endpoints/admin exclusion, authentication and quota/bandwidth configuration, then bounded gateway behavior. Success: sanitized settings evidence plus successful/denied consumer tests. No permission to configure missing controls is implied.
2. **Credential certainty:** owner-held dated rotation/retirement evidence can clear this. If none exists, a separately authorized secure rotation/cutover with replacement-success/retired-key-failure verification is the execution needed. Do not keep searching the same old docs.
3. **Recovery:** inspect any owner-held current backup/restore/rollback records. Otherwise authorize current backup capture and an isolated restore/application recovery exercise, preserving production. Success: recoverable snapshot identity, schema/corpus reconciliation and applicable rollback artifact/procedure validation.
4. **Monitoring and rate acceptance:** inspect current configured health/alert route, owner and delivery evidence, and independent-client/origin/gateway rate behavior. Missing execution proof should be resolved before public consumer exposure or explicitly accepted by the owner as a residual risk, not automatically waved through because publication is only a visibility change. No load or alert test was executed.
5. **Final consumer documents:** current pricing evidence and marked entity/contact/legal choices remain needed before terms approval/application. Coverage is drafted, not published. These are separate from technical failures.

WHO clarification, new content and broader cancer coverage are not blockers for this commercial-only release. The accepted Render wake-up delay is not reopened. Optional full private-table parity is not automatically a new audit requirement. Exact schema/artifact metadata can be captured alongside the existing dashboard/recovery actions.

## Network evidence

Two public read-only probes were attempted after sandbox network errors; results are recorded in `OPERATIONAL-HTTP-FOLLOWUP.json`. A timeout or tool transport error is an access/observation limitation, not proof of API failure. No quota exhaustion, WHO-positive request or privileged mutation was attempted. No private gateway call was possible without authorized access.

Fresh probes completed successfully: `/v1/ready` returned 200 in 28.19 seconds (accepted wake-up), production environment and database connected. `/v1/cancers` returned 200 in 2.55 seconds with COMMERCIAL, private/no-store and rate headers limit 120 / remaining 119. The exempt readiness response reported remaining 120. This is basic live accounting/header evidence, not proof of denial at quota, independent clients, correct proxy trust or cross-worker persistence. Two successful public calls were made; sandbox transport attempts failed before obtaining responses. UTC response timestamp 24 November 03:02 corresponds to the evening of 23 November America/Chicago.

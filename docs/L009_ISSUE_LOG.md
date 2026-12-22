# L009 issue and resolution log

For current deployment evidence see [December 21 staging verification](WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md#december-21-staging-verification). Earlier counts and checkpoint results are historical.

| Issue | Resolution / evidence | Status |
|---|---|---|
| Initial staging PostgreSQL connection failure | Certificate-bundle check revised; connection succeeded. Exact original error and certificate change not retained. | Resolved per project history |
| Neon clone expired after 24 hours | Recreated staging clone with Never expiration; confirmed schema 0006_shared_rate_limits at head; pointed staging Render DATABASE_URL at replacement. | Resolved per owner |
| Render saved environment not active | Save-only does not activate running environment; activate through authorized staging deployment and confirm Live/readiness. | Operational lesson |
| Restricted search returned 200 and empty data despite expected access | Correct header is X-API-Key, not X-CancerInfo-Key; send original assigned key, not its hash or RapidAPI app key. Match exact gateway username and SHA-256 digests in Render. | Resolved; 20 WHO results |
| Credential confusion | RapidAPI app key authenticates marketplace consumer; assigned CancerInfo key binds noncommercial approval; gateway proxy secret authenticates origin path. Never supply proxy secret to consumers. | Resolved |
| Wrong/unknown Facts identifier | Obtain current record.id from authorized Search, not cancer.id; use ids parameter on /v1/facts. | Resolved; 1 WHO record |
| Invalid supplied key silently fell back to commercial | Owner approved generic warning; PR #34 adds publication_use and warnings metadata without changing access, status or content predicates. | Merged; staging verification pending |
| PR #34 CI contract failure | Regenerated-equivalent schema correction in rapidapi/rapidapi-openapi.json (4588a6c); CI #89 passed. | Resolved in CI |
| Credentials exposed in troubleshooting | Rotate affected app/subscriber/proxy/admin credentials as applicable; verify old credentials revoked; no secrets retained in this log. | Open |
| Missing test evidence | Capture 07B/07C headers and post-merge warning/cache evidence; confirm marketplace import and current quotas. | Open |

See [checkpoint](L009_CHECKPOINT_2026-12-13.md) and [staging runbook](L009_STAGING_RUNBOOK.md). Scope is known project history, not a full historical incident audit.

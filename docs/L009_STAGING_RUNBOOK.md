# L009 staging acceptance runbook

## Released phase verification

For the current staging deployment start here. Skip provisioning, credential changes, imports and document restoration. See [December 21 staging verification](WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md#december-21-staging-verification).

1. Confirm the private RapidAPI listing targets staging and the deployed revision matches the candidate. Check /v1/health and /v1/ready.
2. From the private verification folder run `python3 CancerInfoAPI_WHO_Live_Gateway_Test.py --phase released`. Enter credentials only at the hidden prompts. Include a second distinct subscribed account.
3. Expect only the 13 NCI controls for default, invalid key and cross-subscriber calls. The correct account and assigned key must return those 13 plus WHO #4, #6, #22 and #50 only. #23 must stay absent. Check the exact ID set, publication-use headers and generic denial warnings. Do not rely on search page size.
4. Record only revision, time, case results and sanitized counts. A skipped second account leaves acceptance pending. Stop on unexpected delivery and investigate before promotion.

## Prepare isolated environment
1. Confirm target branch launch_blockers; never operate on main or production. Use a private Neon staging clone (Never expiration if appropriate), a staging-only role and connection string; verify the database target and Alembic current/head (0006_shared_rate_limits at checkpoint). Do not reseed a populated clone. Use the reviewed candidate and confirm its manifest.
2. Render service cancerinfo-api-staging points at launch_blockers, with ENVIRONMENT=production for production-like startup safeguards, staging DATABASE_URL and staging-only ADMIN_API_KEY. Configure the two publication secrets below. Save and deploy only when authorized; check /health and /v1/ready and deployed commit.
3. RapidAPI private listing: base URL https://cancerinfo-api-staging.onrender.com, gateway https://cancerinfo-api.p.rapidapi.com. Register GET /v1/search and GET /v1/facts; confirm optional X-API-Key forwarded, gateway owns identity and proxy-secret headers. Use two distinct permitted marketplace test accounts; only A receives restricted approval.

## Configure publication credentials
Generate an assigned key with `openssl rand -hex 32` using a secure local terminal. Hash the exact original without newline using `printf '%s' "$CIAPI_KEY_A" | shasum -a 256` (digest only in deployment config). Similarly hash exact gateway proxy secret. Set RAPIDAPI_PROXY_SECRET_SHA256 to the proxy digest and NONCOMMERCIAL_SUBSCRIBER_KEYS to JSON mapping A's exact gateway username to its key digest. Use the exact owner-verified gateway username for A; keep the account mapping in the private approval register. Do not bind B. Never commit or share secrets; do not use the retired NONCOMMERCIAL_API_KEY_SHA256 setting. Verify configuration and activate on staging only. Consumers supply their own X-RapidAPI-Key plus original X-API-Key when approved, and X-RapidAPI-Host. Do not send gateway proxy secret/identity from consumer.

## Execute the controls
Use RapidAPI Studio or curl with securely entered shell variables. Search: GET /v1/search?q=cancer&source=who-global. A valid key returns NONCOMMERCIAL and only approved matches for the current scope; absent/invalid keys return COMMERCIAL and zero; restore key and repeat. B's app key plus A's CancerInfo key returns COMMERCIAL and zero. Direct Render call with A's CancerInfo key only returns COMMERCIAL and zero.
Find a WHO content record ID from the positive Search response (data.results[].record.id in the runtime schema; if a captured response has data as an array, inspect its shape and use the actual record.id). Do not use cancer.id. Use RECORD_ID placeholder in shared commands. Facts: GET /v1/facts?ids=RECORD_ID. Run 07A valid A, 07B absent, 07C invalid, 07D B app key + A CancerInfo key, 07E direct Render + A key only, 07F restored A. Expect HTTP 200, counts 1/0/0/0/0/1, scopes NONCOMMERCIAL/COMMERCIAL/COMMERCIAL/COMMERCIAL/COMMERCIAL/NONCOMMERCIAL. Check matching ID and WHO attribution on positive cases. 08A/B: both accounts with no CancerInfo key search q=breast cancer&source=nci-us; expect COMMERCIAL, positive count, NCI attribution, no WHO.
For each case capture UTC, request ID, status, X-Publication-Use, Cache-Control private/no-store, Vary, result count, source, attribution and redacted payload. Header evidence missing for historical 07B/07C; recapture. Clear shell variables.

## Follow-up checks from the December 13 checkpoint
Confirm merged SHA dc5a204 (or reviewed descendant) is running on staging. Standard content responses must include meta.publication_use matching header and meta.warnings: [] for absent or valid key, one NONCOMMERCIAL_ACCESS_DENIED warning for supplied but denied key, generic message from publication-use-policy.md. Rotate exposed credentials with authorization; verify old key denied, new key approved, cross-account denied and commercial unaffected. Repeat live controls; verify gateway cache and public schema, optional header and consumer examples. Do not expose secrets or change production. Formal L009 sign-off and Notion/Drive evidence updates are separate.

## Mandatory additional pre-launch gate (December 16)
Complete the [IARC/GCO exclusion audit and staging regression](IARC_GCO_LAUNCH_GATE.md) in both publication scopes before release approval. Do not count existing WHO tests as proof of IARC exclusion.

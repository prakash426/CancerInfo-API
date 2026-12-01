# Authenticated RapidAPI dashboard verification, 23 November 2026

Primary assistant inspection, read-only. Correct project: Cancer Info API, project api_48b1ff4c-1395-437d-b87f-ab9817f6242d, current version v1 (apiversion_f95a6a12-a91a-4f0e-a459-19ace1624c29). No configuration, permissions, credentials, deployments, code, corpus or task statuses changed. WHO remained disabled; no positive WHO request was made. All setting detail dialogs were cancelled without changes.

## Verified current configuration

- General: API Project is Private; public visibility switch off; ownership/rights confirmation unchecked. Base target https://cancerinfo-api.onrender.com.
- Definitions / Endpoints: empty table, No Data, no search filter entered. Playground independently reports No HTTP operations found for selected version. This is a confirmed current-version launch blocker, not merely missing import evidence. No gateway request could be run through the empty playground. No claim about other versions is made.
- Definitions / Security: No security schemes. This concerns additional origin/API authentication and does not mean RapidAPI has no consumer authentication.
- Gateway DNS: rapidapi.com selected. Proxy-secret field is masked; Show secret and Copy were not used. Its presence is not evidence the origin validates it. No configured extra secret header/parameter entries were visible. Threat protection and request-schema validation switches off; these optional controls alone are not scored mandatory launch failures. Size/timeout fields showed 0 with loading state, so effective timeout/size semantics are unverified and no numeric effective value is claimed.
- BASIC enabled, $0 monthly subscription; PRO/ULTRA/MEGA disabled. Request quota detail confirms monthly 1000 and Hard Limit selected.
- BASIC plan detail confirms Rate Limit checkbox unchecked; Require approval unchecked. Earlier documentation of marketplace 10 requests/minute is not the current configuration. Origin 120/minute response headers are a different control.
- Bandwidth platform fee 10,240 units/month (each 1 MB), then $0.001 each. Request quota does not establish a bandwidth spending cap. No subscription was started or changed.
- General health check configured at /health; status FAILURE, last displayed execution 11/22/2026 9:30:09 PM. Dashboard timezone not established; timestamp retained as displayed. This is a recorded platform test failure, not evidence the origin is currently down or proof of its cause. Prior direct readiness is healthy. Alert configuration/delivery was not verified; no alert was triggered.
- Terms of Use field blank; current general descriptions do not include the exact six-cancer/264-record disclosure. Prepared consumer terms and coverage drafts remain unapplied.

## Source pages

- https://rapidapi.com/studio/api_48b1ff4c-1395-437d-b87f-ab9817f6242d/publish/general?pub_hub=true
- https://rapidapi.com/studio/api_48b1ff4c-1395-437d-b87f-ab9817f6242d/publish/definitions?pub_hub=true
- https://rapidapi.com/studio/api_48b1ff4c-1395-437d-b87f-ab9817f6242d/publish/gateway?pub_hub=true
- https://rapidapi.com/studio/api_48b1ff4c-1395-437d-b87f-ab9817f6242d/publish/monetize/public_plans?pub_hub=true
- https://rapidapi.com/PrakashMerepala/api/cancer-info-api/playground

## Remaining operational access limits

The accessible in-app Render service URL redirected to login. Native Chrome showed a GitHub sign-in window, not an authenticated Render dashboard; no login was submitted and no credentials were copied or retained in these reports. Thus current Render deployment/schema, rotation history, backup/restore/rollback and monitoring ownership/delivery could not be refreshed. Earlier same-day Render observations remain historical evidence, not newly verified here. No privileged or gateway HTTP requests were made in this pass.

## Smallest next actions, not executed

1. Authorize importing the reviewed public-only contract into the correct private v1, excluding deferred NCI changes and administrative routes. Then test gateway success, auth denial, errors and commercial WHO exclusion. Do not publish as part of that step.
2. Resolve the BASIC rate-setting mismatch: retain current off setting and correct consumer promises, or separately authorize the intended rate limit; verify enforcement after endpoints exist. No setting choice was inferred here.
3. Inspect health-check failure detail and actual readiness/timeout configuration with suitable access before claiming monitoring acceptance. Accepted cold-start behavior remains settled; do not infer it caused the failure without evidence.
4. With authenticated Render/owner records, clear credential certainty and current recovery evidence; if unavailable, separately authorize the concrete rotation/recovery execution rather than another broad review.
5. Complete and approve terms/disclosure using the now verified quota/fee facts, then apply only under separate authorization. WHO stays disabled.

Verdict: NO-GO for public marketplace launch. The empty current endpoint definition is a confirmed configuration blocker. Current consumer-authentication/gateway behavior remains untested, and rate-limit copy is inconsistent with the configured plan. Recovery and credential certainty remain evidence gaps, not confirmed failures.

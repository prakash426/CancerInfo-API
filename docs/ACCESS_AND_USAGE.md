# Hosted API access and usage

## Candidate coverage, December 10, 2026

The earlier corrected candidate contained 260 published records across six cancer types, with 320 in the historical approved-noncommercial manifest. Those historical counts do not describe the December 20 staging rights reconciliation. The cancer directory includes entries with no published records. Approved RapidAPI subscribers presenting their assigned CancerInfo key through the gateway can access only individually cleared WHO facts whose source documents are also eligible. Staging has four individually approved noncommercial WHO facts; see the [WHO record rights checkpoint](WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md). Use `/v1/coverage` for current counts; the published corpus governs, not marketing copy.

## Basic subscription

Owner-confirmed configuration and screenshots, October 2, 2026:

| Setting | Basic plan |
| :--- | :--- |
| API subscription price | $0 per month |
| Request allowance | 1,000 requests per month |
| Request quota behavior | Hard limit: further requests are blocked until the quota period resets |
| Rate limit | 10 requests per minute |
| RapidAPI Bandwidth Platform Fee | Pricing screen shows 10,240 MB per month, then $0.001 per additional MB |

The $0 price refers to the API subscription. RapidAPI separately charges the consumer for bandwidth above the included allowance. A hard request quota does not cap bandwidth charges. Review the [current RapidAPI Pricing tab](https://rapidapi.com/PrakashMerepala/api/cancer-info-api/pricing) before subscribing or using the API.

These are the owner-reported plan settings, not proof of gateway enforcement or an availability commitment. Backend request limits are separate. The listing remains a private launch draft until release acceptance and publication approval are complete.

## Software and source content

The repository's MIT license covers software. It does not establish hosted service pricing or grant blanket permission to reuse third-party source content. Preserve citations and follow the applicable source restrictions and approved service terms. Document-level rights decisions are described in [Content rights and attribution](CONTENT_RIGHTS_AND_ATTRIBUTION.md).

## Service access versus downstream rights

API access, including any paid subscription tier, is access to the hosted service only. It does not grant downstream redistribution, sublicensing or extraction rights beyond what each response citation states in `publication_status`, `reuse_conditions`, `commercial_redistribution_allowed`, `noncommercial_redistribution_allowed`, `approved_publication_content_types`, `attribution_text` and `rights_evidence_url`. The server cannot technically determine how a developer will use, store or republish data after delivery; downstream compliance is a contractual obligation on the consumer, not a technically enforced guarantee.

WHO-gated content (permission 202610792, approved subscribers with their assigned keys only): paid API access does not by itself invalidate the permission, and WHO-derived outputs may be incorporated into third-party applications within the existing licence, but no independent WHO sublicensing rights are granted. Standalone WHO redistribution and unrestricted extraction remain prohibited. Commercial and default responses exclude WHO entirely.

## Support

Use the RapidAPI inbox for API support. The owner has chosen to check messages once daily. No guaranteed response time or continuous support coverage is promised. The contact email was confirmed by the owner; published routing has not been independently rechecked.

## Consumer-facing pricing wording

The Basic plan has a $0 monthly API subscription, with 1,000 requests per month and a hard quota limit, plus a rate limit of 10 requests per minute. RapidAPI bandwidth platform charges may apply separately. See the current Pricing tab for allowances and charges before using the API.

## Evidence

- Plan price/rate-limit screenshot and request-quota/pricing screenshots supplied by the owner on October 2, 2026.
- [RapidAPI: Connecting to an API](https://docs.rapidapi.com/docs/connecting-to-an-api), Bandwidth Platform Fee section: bandwidth above the included subscription allowance is charged to the consumer.

This policy supersedes earlier unrestricted-access and permanent charge-free promises in project collateral. Prices and limits can change; the published plan governs each subscription.

## December 13 staging access checkpoint

The private listing successfully exercised commercial access with both test subscribers without a CancerInfo key and WHO access only with the approved account/key/gateway combination in tested scenarios. At that checkpoint, gateway response headers showed 500,000-request limits during testing; this is not confirmation of current public pricing or quota enforcement. Reconcile the live plan settings before publication. The optional CancerInfo header is `X-API-Key`, distinct from the marketplace `X-RapidAPI-Key`. PR #34 adds generic denial metadata; see the December 21 staging results and confirm the marketplace schema separately. See [checkpoint](L009_CHECKPOINT_2026-12-13.md).

## IARC/GCO permission decision (December 16 addendum)
IARC declined the proposed API reuse on November 2, 2026, and allowed direct links. The intended release policy excludes IARC/GCO-derived material from both publication scopes; direct linking only. Enforcement is pending verification under the [blocking launch gate](IARC_GCO_LAUNCH_GATE.md).

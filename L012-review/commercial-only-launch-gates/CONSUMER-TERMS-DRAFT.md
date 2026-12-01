# Hosted-service terms draft (owner/legal review required)

Status: draft only, 23 November 2026. Not legal approval or publication authorization. Separate from the MIT software licence, which covers code, not the hosted service or source content.

Correction note, 23 November 2026: qualified the every record provenance claim (contract fields are optional; only sampled records observed); linked each source-specific claim to its exact policy evidence; reframed support frequency as owner-reported practice with no SLA; reframed plan figures as owner-reported and unverified current; replaced the termination assurance with obligation-preserving language. No contact, entity, jurisdiction, refund, retention, or SLA term was invented. All material choices stay marked below. WHO access stays disabled with no promised WHO tier.

## 1. Service and informational use only

CancerInfo API provides informational cancer data aggregated from authoritative health organizations for developers and researchers. It offers no diagnosis, personalized advice, emergency service, drug selection, or dosage. Preserve clinical, country, date, and scope context when presenting data. Rated: informational use; no clinical guarantees.

## 2. Coverage, provenance, and attribution

Coverage is the 264-record commercial v1 disclosed in the coverage statement (ovarian-focused; 19 registered cancers empty). Sampled records carry source citations with `attribution_text` and `reuse_conditions`; consumers must preserve and display the provenance supplied with each response. Evidence: sampled record in `L012-review/fixed-data-launch-final-check/LIVE-SMOKE-EXTRA.json`; both fields are optional in the contract (`app/schemas/content.py`), so per-record presence is not asserted beyond what each response carries.

Source-specific conditions, each tied to its exact approval:

* NCI-derived text: adapted with credit, no endorsement implied, no logo or PDQ trademark licensed, text/data only. Evidence: `policies/publication-20261102.json` attribution and reuse wording plus the live sample above.
* NHS excerpts: unchanged copies with copy date and source link under OGL v3.0; no endorsement; a paid service must not levy a specific charge for NHS content. Evidence: `policies/nhs-cdc-excerpts-20261102.json`, `docs/NHS_CDC_PUBLICATION.md`, and the official NHS terms reviewed there (see that document for the exact URLs).
* CDC material: no endorsement implied; preserve notices; no logos or framing. Evidence: `docs/NHS_CDC_PUBLICATION.md` and the official CDC pages reviewed there.

Commercial API access is not ownership of source content and does not permit reselling any source's content beyond its stated conditions. API terms grant no rights held by source publishers, and nothing here widens or narrows the settled per-record permissions.

## 3. WHO exclusion

WHO records are excluded from all commercial responses in this release and require separately approved noncommercial use, which is not enabled. A marketplace subscription does not grant WHO access or imply WHO endorsement. No WHO tier is promised. Evidence: `L012-review/live-who-filter-check/RESULTS.md`.

## 4. Subscription, quotas, and platform charges

[UNRESOLVED: current dashboard values not verified in this pass.] Owner-reported Basic plan figures from 2 October 2026 (`docs/ACCESS_AND_USAGE.md`, now stale, do not treat as current fact): $0/month API subscription, 1,000 requests/month hard quota, 10 requests/minute rate limit; RapidAPI bandwidth charges (reported 10,240 MB included, then $0.001/MB) apply separately and are not capped by the request quota. Gateway enforcement of these settings is unverified. The published plan governs each subscription; confirm the live Pricing tab before publishing.

## 5. Credentials, acceptable use, and availability

Protect API credentials; never share or embed them in client code. No bypassing quotas, rate limits, publication-use controls, or access restrictions. Service runs on hosted infrastructure with best-effort availability: after inactivity the first request may take about 25 to 30 seconds to wake; no uptime SLA is offered. Abusive, unlawful, or misleading medical use may be suspended.

## 6. Updates, support, and liability (draft contractual language)

Coverage and endpoints may expand with dated changelog entries; breaking changes will be versioned with reasonable notice. Support via the marketplace inbox; the owner-reported practice is inbox review about once daily (`docs/ACCESS_AND_USAGE.md`), with no response-time guarantee and no continuous coverage promise. [UNRESOLVED: jurisdiction, legal entity, contact details, retention, refunds.] To the maximum extent permitted by law, the service is provided as-is without warranties, and liability is limited to amounts paid for the service in the preceding [UNRESOLVED: period].

## 7. Source-rights and termination

If a source's terms require removal or restriction of content, affected records may be withdrawn or relabeled, subject to all applicable source terms, contracts, and laws, including any duties those sources of obligation impose. API terms grant no rights held by source publishers. Subscription start and end follow the marketplace subscription controls; billing consequences follow the marketplace billing terms and applicable law.

## Material owner/legal choices outstanding

Jurisdiction and legal entity; support contact publication; data retention; refund rules; any SLA beyond best effort; final wording sign-off.

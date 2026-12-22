# Publication by content type and approved use

An ELIGIBLE label is necessary, never sufficient. Every citation must still
have exact document/source/URL linkage, review evidence, reviewer, date,
permissible-use determination, redistribution permission, attribution and
resolved third-party rights. Mixed evidence must clear every citation.

## Content types

STRUCTURED_EXTRACTION and DERIVED_SUMMARY require derived_summary_allowed.
They do not require full_text_storage_allowed for delivery. This does not
approve retention of source full text by ingestion or research systems.
SOURCE_CONTENT requires explicit type approval and full_text_storage_allowed.
Translation, AI normalization and manual curation also require explicit type
approval and derivative permission; a summary flag alone cannot approve them.
Unknown and missing record types are withheld. Consensus is DERIVED_SUMMARY.
Historical versions need their own verified type for noncommercial delivery;
current record labels do not retroactively clear historical text. New refresh
snapshots record their content type. Older history remains preserved internally.

## Noncommercial approval

Migration 0004 adds nullable noncommercial_redistribution_allowed and
approved_publication_content_types to source_documents. It does not modify any
existing content or rights decisions. Missing approval means no access.
A rights owner must approve the exact downstream use in permissible_use and
supporting evidence, set redistribution_allowed and the noncommercial decision
true, and list the permitted ContentType values. Existing commercial and
full-text flags must remain truthful. No free-text inference or automatic
conversion of existing ELIGIBLE labels is performed.

For restricted access, the subscriber calls through RapidAPI with their assigned
`X-API-Key`. CancerInfo checks the RapidAPI proxy secret and uses the gateway's
`X-RapidAPI-User` username to look up that subscriber's key digest. An exact
pair grants the reviewed noncommercial scope. Missing, ambiguous, mismatched
or revoked credentials receive the default commercial scope. Direct origin
calls with the subscriber key alone also receive the default scope.

Configure the origin through deployment secrets:

- `RAPIDAPI_PROXY_SECRET_SHA256` is the lowercase SHA-256 digest of this listing's
  RapidAPI proxy secret (hash the exact value with no trailing newline).
- `NONCOMMERCIAL_SUBSCRIBER_KEYS` is a JSON object mapping exact gateway usernames
  to the lowercase SHA-256 digest of each subscriber's assigned CancerInfo key.
  Generate a unique random key of at least 32 characters after reviewing the
  subscriber, application, monetization and intended use. Keep the approval
  register outside Git.
- The former `NONCOMMERCIAL_API_KEY_SHA256` list grants no access. Migrate
  only grants with a confirmed username. An empty mapping or missing gateway
  digest keeps restricted access disabled. Remove the binding and reload all
  instances to revoke access, or replace its digest to rotate the key.

Successful standard content responses include `meta.publication_use` and `meta.warnings` as well as `X-Publication-Use`, document permissions and attribution. If an `X-API-Key` header is supplied but the request cannot authorize noncommercial access, the response retains its commercial scope and includes one generic warning with code `NONCOMMERCIAL_ACCESS_DENIED` and message:

> The supplied CancerInfo API key could not authorize noncommercial access for this request. Verify your assigned key and subscriber account. Only commercially eligible content is available.

No key supplied or successful authorization produces an empty warnings array. The warning does not distinguish invalid, revoked, cross-account, malformed or untrusted-gateway requests. Existing HTTP statuses, error envelopes and cache directives are unchanged.
They use `Cache-Control: private, no-store` and vary on the subscriber key,
gateway identity and proxy secret. Preserve these directives through the gateway.
Developer keys constrain API access; they cannot prevent copying or grant
rights absent from the underlying permission.

## WHO remains restricted

Permission chronology (historical licence records and owner decisions unchanged):

- October 23, 2026: original WHO licence for request 202610792, with its
  stated limitations. Commercial downstream rights were not established.
- November 3, 2026: owner-approved noncommercial implementation. 48 WHO
  document decisions approved for noncommercial structured extraction
  (60 active WHO records), recorded in the noncommercial manifest. See
  [WHO noncommercial publication](WHO_NONCOMMERCIAL_PUBLICATION.md).
- November 24, 2026: WHO clarification. Paid API access does not in itself
  invalidate the permission, and WHO-derived outputs can be incorporated
  into third-party applications within the existing licence. No independent
  WHO sublicensing rights are granted. Standalone WHO redistribution and
  unrestricted extraction remain prohibited.

Commercial and default API responses exclude WHO; keep commercial approval
false. Noncommercial delivery requires the approved subscriber and their assigned key, plus the
existing document-level restrictions **and exact individual WHO structured-fact clearance** in the record gate. The prior 60-record manifest is historical. Four exact noncommercial approvals and 28 held documents were confirmed on staging on December 21. See the [P0 checkpoint](WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md). No new WHO or third-party permission or API key is granted
by this change. Do not treat research/staging records as cleared public
data. No further WHO contact is planned at this stage; remaining questions
stay documented with the existing restrictive behavior retained.

## Release procedure

Before deploying this code, back up the database and rehearse migration 0004
on a clone. The existing startup check rejects the old schema. Apply the
additive migration deliberately; never reseed, restamp or replace the corpus.
Approve only an evidenced subset, validate the expected public manifest and
repeat regression checks. Updating schema or rights in production, merging to
main and deploying require a separate authorized release step.

## November 2 corpus decision

The exact, reviewable transition is in policies/publication-20261102.json.
It is bound to document IDs, original URLs, content hashes and prior field values,
and declares the exact public record manifest. The controlled script defaults
to a transaction rollback; applying it requires the explicit apply option.
It refuses changed documents, later conflicting decisions, unsupported fields
and unexpected public visibility. Repeated application is a no-op.

The release subset has 246 active records from 24 reviewed documents: NCI text,
MedlinePlus's own topic summary, Te Aho o Te Kahu text and reviewed AIHW, CBS,
Eurostat, ONS and Statistics Canada observations. Attribution and licence
conditions are included in response provenance. Five dataset documents retain
the catalogue original_url while canonical_url identifies the exact reviewed
resource cited by the data. Citations, statistics and all historical data are
unchanged; unrelated same-publisher URLs still fail.

WHO remains PERMISSION_PENDING. NHS remains REVIEW_REQUIRED pending its
adaptation/attribution handling; the CDC item remains REVIEW_REQUIRED because
its policy could not be reverified for this release. No research record is
removed. This is a deliberately smaller public subset, not loss of corpus data.

The subsequent NHS/CDC excerpt release is described in
[NHS and CDC publication](NHS_CDC_PUBLICATION.md). It clears only 17 unchanged
NHS excerpts and one exact CDC paragraph, using per-record review hashes and
mandatory notices on category, search and history responses. The original
paraphrases stay internal; WHO remains permission-pending. Apply migration
0005 first, deploy the new notice-aware code, then activate the reviewed plan.
This prevents the preceding release from publishing history without notices.

## IARC / GCO (December 16 addendum)
The November 2, 2026 written denial covers the proposed structured reuse of IARC material and GCO statistics; direct linking was allowed. The operational release decision is link-only, with no IARC/GCO-derived material authorized for either publication scope. WHO permission does not extend to this source. Verify actual enforcement before launch under the [IARC/GCO blocking gate](IARC_GCO_LAUNCH_GATE.md); this policy entry alone does not establish database or runtime compliance.

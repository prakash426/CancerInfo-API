# Marketplace and client artifacts

| File | What it is |
| :--- | :--- |
| [`rapidapi-openapi.json`](rapidapi-openapi.json) | Public OpenAPI 3.1 contract: the 15 public `GET` routes, with administrative routes removed. Server: `https://cancerinfo-api.onrender.com`. |
| [`postman_collection.json`](postman_collection.json) | Ready-to-run Postman collection. `baseUrl` defaults to the hosted API; set it to `http://localhost:3000` for local work. |

## Run the collection against a release candidate

Set `baseUrl` to the candidate URL and run the collection in Postman. The 13 examples check response bodies and status codes, including a cited fact, country filters, pagination, an empty category (200), an unknown category (404) and an invalid page number (422). Several assertions use the frozen release dataset. For a different dataset, select a currently published fact ID and update the country and empty-category examples to match its coverage.

## Regenerating the public contract

The public file is generated from the running application's schema, and checked against the committed export in CI:

```bash
python scripts/export_public_openapi.py
```

`tests/test_public_contract.py` fails if the committed file no longer matches the runtime contract or if an administrative route leaks into it. Regenerate and commit the file whenever a public route, parameter or response model changes.

## Marketplace listing

Plan allowances, quotas and platform fees for the marketplace listing are documented in [Hosted API access and usage](../docs/ACCESS_AND_USAGE.md). The published Pricing tab on the marketplace always governs a subscription.

### Listing copy for review

CancerInfo API serves structured cancer information with source citations, country filters and per-record reuse conditions. As staged on December 22, 2026, the default scope contains 277 records across 12 of the 25 listed cancer types with varying coverage: 251 ovarian records, six breast, four each for colorectal and lung, three cervical, two each for pancreatic and prostate, and one each for bladder, liver, non-melanoma skin, penile and vaginal cancers. A directory listing does not mean facts are available, and a published fact does not establish a complete profile. Check `GET /v1/coverage` for counts by cancer and category availability. Four WHO facts are individually approved for approved noncommercial access only; all other WHO records remain withheld. Use the API for informational purposes. Clinical trial matching and treatment recommendations are outside this listing.

### Private gateway acceptance

1. Recover access to the existing provider listing after the denied ownership transfer. Keep the listing private while validating it. Record the provider support case privately if recovery is needed.
2. Import the public OpenAPI export in the existing project's Studio definition. Compare all 15 public GET paths with the export and check that administrative operations are absent. Confirm the HTTPS origin and use the gateway host shown in the listing. [RapidAPI import documentation](https://docs.rapidapi.com/docs/add-api-getting-started)
3. From a subscribed test app, use the gateway host and app key shown by the Hub. Request `/v1/coverage`, then `/v1/cancers/ovarian-cancer/symptoms?country=GB`. Compare counts, jurisdiction and citations with the accepted candidate. RapidAPI uses `X-RapidAPI-Host` and `X-RapidAPI-Key`. An approved subscriber also supplies their own assigned CancerInfo `X-API-Key`. The gateway supplies the subscriber identity and proxy secret. Keep that optional origin header unset for default subscribers. [RapidAPI authentication](https://docs.rapidapi.com/v2/docs/configuring-api-authentication)
4. Verify gateway denial for an unauthorized app, Basic plan enforcement, query forwarding, and cache isolation across approved and default request scopes. Use private test credentials and retain only redacted results. Confirm pricing, bandwidth fees, service terms and support routing in the private listing before requesting publication approval.
5. Use two separate RapidAPI subscribers and the same restricted fact URL.
   Check approved then ordinary, ordinary then approved, and overlapping calls.
   Confirm that only the approved subscriber with their assigned key receives
   the restricted fact. Present that same test key through the other subscriber
   and verify the response body omits the fact. Check the publication-scope,
   cache-control and Vary headers. Repeat after revoking the synthetic binding.
6. Confirm the gateway controls `X-RapidAPI-User` and `X-RapidAPI-Proxy-Secret`
   even when a client supplies those headers. Keep subscribers' CancerInfo keys
   out of shared plan secrets and static transformations. Use the
   [origin configuration](../docs/publication-use-policy.md#noncommercial-approval)
   and [RapidAPI gateway header reference](https://docs.rapidapi.com/docs/additional-request-headers).

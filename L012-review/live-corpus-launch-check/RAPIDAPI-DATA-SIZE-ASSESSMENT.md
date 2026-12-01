# RapidAPI data-size and launch-scope assessment

Researched 23 November 2026. Advisory only; no listing was created or changed, no cancer content collected and no code, corpus, permission or deployment changed. Rapid Hub/API Hub is the RapidAPI marketplace at rapidapi.com in this assessment.

## Verdict

A small dataset can support a scoped public v1. I found no published minimum record count, dataset size or number of cancer types in the official listing setup, general-tab/visibility guidance or provider obligations reviewed. This is absence of a stated quota in those sources, not a guarantee of marketplace acceptance or an assurance that no additional account/category review applies. Rapid retains discretion over listings. Continued data additions do not require holding a clearly scoped initial release until all cancer categories are complete.

The present dataset is sufficient to consider a focused ovarian-first developer release after operational release gates pass. It is not sufficient to market as comprehensive coverage of 25 cancers. My product recommendation is a free scoped initial v1, transparent source/country/category coverage, example responses and a visible dated changelog. Do not resume deferred collection just to reach an invented minimum.

## Actual commercial scope

264 eligible records across six cancer types. Ovarian: 251 (about 95 percent); breast: four; colorectal: three; lung: two; prostate: two; pancreatic: two. The remaining 19 registered cancer types have no records in the ordinary commercial response. Record counts are not clinical-topic completeness or independent unique fact counts; statistical observations and differently scoped records can inflate volume relative to article coverage. The 21-type/324-record noncommercial eligibility is not the standard marketplace entitlement and must not be advertised as unlocked by a RapidAPI subscription.

Positioning recommendation: source-attributed ovarian cancer information/statistics with limited introductory coverage of five other cancers, expanding in later releases. Keep informational/not-medical-advice boundaries and accurate source timestamps. Publish current coverage by cancer/category and show empty coverage honestly. Do not represent a roadmap as already available data or promise an unapproved expansion date.

## Marketplace findings and examples

Official setup focuses on API name, description, category, definitions/OpenAPI, base URL, documentation, terms, security and visibility. The guidance does not list a numeric corpus floor. Provider terms require accurate representations and sufficient rights to offer the API; they do not make a source publisher's restrictions disappear.

The marketplace has a top250Drugs listing and Cancer Data with named cancer-related endpoints, illustrating that narrow catalogue/data products are listed. Their existence does not prove their current backend works, their true dataset size, commercial success, or our eligibility. No subscriptions, paid tests or health predictions were used as evidence of quality.

## Launch priorities for this fixed dataset

1. Present a narrowly scoped, accurate public v1 and useful examples based only on existing commercially eligible data. Inspect category coverage rather than treating six cancer names as six complete profiles.
2. Resolve the observed live serving latency before promotion: coverage was about 16.8 to 17.75 seconds warm, and an initial readiness request was about 34 seconds. These are observations, not a published RapidAPI rejection threshold. Rapid exposes latency and service-level metrics to consumers.
3. Verify the actual marketplace gateway/authentication, rate limits, public OpenAPI, errors and attribution/source links. RapidAPI's X-RapidAPI-Key is distinct from our approved noncommercial X-API-Key; subscription does not confer WHO rights.
4. Keep WHO out of the standard commercial package. Noncommercial key issuance and downstream-use approval remain their own separate workstream and are not prerequisites for listing this commercial subset.
5. Preserve version compatibility and publish a dated coverage/changelog update as data is separately approved for future releases.

## Sources checked

- RapidAPI adding APIs: https://docs.rapidapi.com/docs/add-api-getting-started
- RapidAPI general listing, visibility and health-check guidance: https://docs.rapidapi.com/docs/hub-listing-general-tab
- Provider obligations: https://rapidapi.com/page/terms (search-indexed official text; direct open returned only the page shell)
- Listing metrics and false-advertising guidance: https://docs.rapidapi.com/v2/docs/faqs
- top250Drugs listing/pricing: https://rapidapi.com/pherzerin/api/top250drugs/pricing
- Cancer Data listed endpoints: https://rapidapi.com/adrienpelletierlaroche/api/cancer-data/tutorials
- Marketplace and additional-provider keys: https://docs.rapidapi.com/docs/keys-and-key-rotation
- Local verified commercial coverage: LOCAL-PUBLIC-COVERAGE.json in this folder, previously reconciled exactly with live public coverage.

No direct confirmation from Rapid support was requested; no guarantee of listing approval or paid demand is asserted. Dataset size is not the demonstrated operational blocker in the evidence reviewed.

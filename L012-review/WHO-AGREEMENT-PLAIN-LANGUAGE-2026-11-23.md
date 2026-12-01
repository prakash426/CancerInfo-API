# WHO agreement in plain language

Reviewed 23 November 2026. Evidence-only interpretation; no rights, eligibility flags or project configuration changed.

## What we actually have

Request 202610792 was granted on 23 October 2026. It is a **non-exclusive** licence: WHO can license the same material to others. It is not ownership, exclusivity or WHO endorsement.

The grant and attached request must be read together with WHO's clarification correspondence. The request explicitly describes Cancer Info API, developers/researchers/apps, structured responses and distribution directly or through RapidAPI. WHO confirmed the scope was selected metadata, structured facts, concise summaries and limited attributed excerpts, not complete pages. The licence remains subject to restrictive terms.

Sources:

- `/Users/prakash/VS Code/CancerInfo-API/permissions/WHO License & Agreement.pdf`: grant and clauses 1–16, pages 1–4; attached request, pages 4–6.
- `/Users/prakash/VS Code/CancerInfo-API/permissions/WHO Request Communication.pdf`: WHO clarification, page 1; detailed proposed delivery model, pages 1–2.
- WHO current general guidance: https://www.who.int/about/policies/publishing/copyright and https://www.who.int/about/policies/publishing/permissions . These support the need for commercial permission; they do not expand our specific grant or automatically license every WHO page.

## Our API: allowed within the described use

- Include selected information from covered WHO-owned cancer material within Cancer Info API and distribute that product worldwide, including through RapidAPI. Keep page identity, citations and direct source links. Example: selected breast-cancer risk-factor fields with the WHO page title and source URL. Clauses 1 and 3; clarification pages 1–2.
- Let users access the licensed Product. Clause 1 expressly allows licensing the Product to its users. It does not allow standalone licensing or sublicensing of WHO material.
- Adjust format/style for the Product. Example: organizing a permitted excerpt in JSON fields while preserving meaning. Clause 5. The application describes structured facts and concise summaries, but that does not permit arbitrary rewriting, translation or substantive alteration.
- Use published validated updates in the Product, subject to review. WHO does not promise to supply updates; new editions require a new licence. Clause 4. The request for standing future-page permission is not proof that every future page is automatically covered.
- Use AI only as required for the licensed use and within clause 6. Keep source metadata; attribute verbatim excerpts to WHO with source links. Generated text must not be presented as WHO-authored. Include responsibility/medical-use notices. This is not permission for unrestricted model training or public dataset release.

## Our API: prohibited or not cleared

- Full fact-sheet/page mirrors, full-text dumps or standalone WHO datasets are outside the clarified delivery model. A JSON wrapper does not make a full-page copy acceptable.
- We cannot sell or sublicense the underlying WHO material as if we owned it. Clause 1 permits use of the Product but prohibits standalone distribution and sublicensing of Licensed Materials.
- Clauses 7–8 restrict commercial/promotional uses and prohibit advertisements anywhere in the app. A paid API, ad-supported app or sponsored commercial use is not cleared merely because the request mentioned a commercial environment or RapidAPI. The attached form also says no selling, advertising or external sponsorship. Written clarification is needed for a business model that departs from those representations.
- No WHO logo or endorsement claim. Do not say “WHO-approved API.” Bibliographical attribution is required, but clause 9's broad restriction on use of the WHO name conflicts in wording with the attribution obligation. Keep factual source citations distinct from branding; obtain clarification for any proposed broader name use.
- No third-party photos, figures, maps or other separately owned material through this grant. Verify ownership for each item. WHO hosting is not ownership proof.
- No release into public LLMs or unrestricted third-party reuse without explicit written authorization. Clause 6. Do not assume sending excerpts to an external AI service is automatically covered; check its use, retention and reuse terms against the licensed scope.
- No automatic permission for new editions, unrelated WHO products, translations or material transformations. Exact scope and written conditions govern.

## Consumers building apps with our API

An API key controls access. It does not create legal reuse rights. “Free app,” “research” and “noncommercial” are useful context, not automatic approval.

- **View selected, attributed WHO information through Cancer Info API**: Within the described Product-use model, subject to its conditions.
- **A free educational app displays a limited attributed API response, preserves source links and avoids ads/endorsement**: Consistent with the described audience and delivery model, but independent app redistribution rights and applicable consumer terms must be confirmed; the grant does not expressly provide unlimited downstream rights.
- **A free research app with ads or commercial sponsorship**: Not automatically cleared. No-price access does not remove commercial context or the no-ad restriction.
- **Paid health app, subscription feature, company promotion or paid API resale using WHO responses**: Not cleared by this record. Seek written WHO authorization for the exact model, either through our licence clarification or the consumer's own permission.
- **Copy our WHO responses into a downloadable dataset, separate API, content library or complete-page substitute**: Standalone redistribution/sublicensing is prohibited under our grant. Separate applicable rights would be needed.
- **Strip citations, show a WHO logo, or claim WHO endorses the consumer's app**: Not permitted under this grant.
- **Train a public model or release WHO-derived training data for unrestricted reuse**: Requires explicit written authorization; our API access does not grant it.
- **Use non-WHO responses only**: WHO terms do not themselves govern those records; each source's own rights still apply.

## The real unresolved questions, without reopening settled reviews

1. **Commercial API/app model:** Clause 1 allows licensing the Product, but clauses 7–8 restrict commercial activity and ads. The request's commercial-environment wording does not safely override those restrictions. Ask WHO to explicitly approve any planned charges, sponsorship or ad-bearing consumer app before enabling WHO for that use.
2. **Downstream integration:** API consumers are explicitly named in the request, so it would be wrong to say all app use is forbidden. It would also be wrong to promise unlimited copying/republication. Clarify the exact permitted display, storage/cache, onward distribution and AI use in consumer apps and how restrictions must pass through.
3. **Future material and transformations:** The request seeks broad future coverage and structured summaries; the terms require a new licence for new editions and written permission for alterations beyond format/style. Do not infer blanket future or transformation rights.

These are interpretation boundaries, not evidence that WHO revoked the grant or that settled per-record approvals must be undone. Current commercial exclusion remains the safe technical boundary; do not silently broaden existing permissions.

## Practical example

A developer calls our normal commercial endpoint for breast-cancer information: return commercially eligible sources and exclude WHO. If a separately reviewed noncommercial use is approved and enabled, an authenticated call may include permitted WHO-derived fields, citation and source link. That access still does not authorize the developer to sell the WHO responses, remove attribution, add a WHO endorsement badge or publish them as an unrestricted dataset.

## Responsibilities that continue after approval

Preserve attribution, provenance and permitted scope; validate updates rather than assuming WHO supplies them. WHO provides no warranty and we remain responsible for our outputs. False application representations or breach can automatically terminate the licence; WHO can also terminate by notice. Clause 12 allows at most 90 days to cease further distribution to additional customers and expressly preserves continued use for customers already supplied. Do not invent a universal retroactive-deletion obligation from that clause. Any concrete termination handling needs the actual notice and affected-use review.

We have a conditional licence for the described API product, not ownership of WHO content and not a transferable permission slip for every app calling it. Noncommercial access is necessary under current project policy but is not, by itself, sufficient to approve every downstream use.

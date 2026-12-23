# Fact ID lookup

For current deployment evidence see [December 21 staging verification](WHO_RECORD_RIGHTS_LAUNCH_CHECKPOINT.md#december-21-staging-verification). Earlier counts and checkpoint results are historical.

`GET /v1/facts?ids=<comma separated IDs>` resolves up to 50 content record and consensus item IDs for saved citation revalidation. It returns `{"data": [...], "meta": {...}}`. Each item uses the same `SearchResultItem` schema and serializer as `/v1/search`, including cancer, record, consensus and source fields. The request order is retained; repeated IDs appear once. Lookup results have an empty `matched_terms` list because no text query was run.

Unknown, inactive and withdrawn IDs are omitted. The response remains HTTP 200, including when no IDs resolve. Missing, empty or malformed ID lists and lists over 50 return the existing HTTP 422 `VALIDATION_ERROR` envelope. The route uses the same request headers, rate limit, publication use key and rights gates as the other public endpoints. No database migration or new configuration setting is required.

Example:

```bash
curl 'http://localhost:3000/v1/facts?ids=record-id,consensus-id'
```

For local development, create a virtual environment, install `requirements.txt`, set `DATABASE_URL` to a disposable SQLite database, run `alembic upgrade head`, run `python scripts/bootstrap.py`, then start `python -m uvicorn app.main:app --host 127.0.0.1 --port 3000`. The root README contains the full commands and production configuration notes.

The [deployed API](https://cancerinfo-api.onrender.com/v1/facts?ids=47567f24-2d21-4ab3-929b-6fc95ccfe758) and generated `/openapi.json` include this route. The checked in `rapidapi/rapidapi-openapi.json` is a public only export with 15 paths, including `/v1/facts` and no administrative operations. It can be regenerated with `python scripts/export_public_openapi.py`. The file's presence does not establish that the RapidAPI marketplace catalog has been updated or that its gateway has accepted the route; test that separately before routing CancerLens through RapidAPI.

## December 13 staging checkpoint

The private RapidAPI listing successfully exercised this route against staging. The authorized WHO content record returned one result; absent, wrong, cross-account and direct-origin credentials returned zero; restoring the correct gateway/account/key restored one. Use `record.id` from authorized search, not `cancer.id`. The merged warning enhancement is covered by passing CI but not yet by post-merge live tests. See [L009 runbook](L009_STAGING_RUNBOOK.md) for reproduction and evidence gaps.

# L012 NCI batch 01 implementation

The owner's approval covers four exact eligible text hashes, not a publisher-wide
permission or a deployment. The manifest is `policies/nci-l012-batch-01.json`.
Original evidence and approval records live in `L012-review/retrieval-batch-01/`.
These local research artifacts are not bundled into the public API contract.

The importer appends four SOURCE_CONTENT records, four citations, four versions,
and three dedicated reviewed-excerpt document snapshots. It never rewrites old
content, citations, document decisions or WHO provenance. The document hash is a
digest of the original excerpt-set manifest, not a purported full-page hash.
All source and output text hashes are checked before import. A repeat is a no-op;
changed evidence or conflicting existing objects fails the entire transaction.

New NCI excerpts use NCI_REVIEWED_EXCERPT, separate from the existing unchanged
NHS/CDC mode. Every excerpt must also pass the existing document rights gates,
exact text/quote/URL/copy-date checks and a scoped owner-approved record review.
Category, search, fact lookup and history preserve the same per-excerpt source
title, URL, attribution, presentation, scope labels and exact limitations. The
PDQ excerpts are identified as excerpts, never complete NCI PDQ summaries. No
image, caption, video content, logo or whole-page reuse is approved.

## Update handling

The initial source-verification time is the recorded retrieval time, not the
implementation or owner-approval date. The conservative operational deadline
is 30 days after that verification: 21 December 2026 at 20:01:26 UTC
(14:01:26 America/Chicago). This interval is a local safety policy, not an
asserted publisher licence requirement. At the deadline every read withholds
the affected text and its history automatically. Missing/malformed dates,
missing limits, mismatched cancer/category/audience/country, or changed text
also withhold it. No network fetch or automatic content replacement occurs.

For an update, preserve the old evidence; retrieve and compare a separate new
snapshot, review its scope and rights, and approve exact new eligible hashes.
Use a new reviewed version/release rather than editing an approved version or
extending its deadline without verification. The initial-batch importer refuses
conflicting objects; it is not an automatic refresh or production migration tool.

## Validation and activation boundary

The controlled importer requires an explicit separate existing SQLite candidate
copy. It defaults to rollback and forbids the frozen database, including a hard
link to that database. Explicit application imports only into that candidate.
The module's transaction and publication checks are also tested against the
migrated PostgreSQL schema on disposable local databases.

The completed local candidate and evidence are under
`L012-review/retrieval-batch-01/implementation/`. Its publication manifests add
exactly the four reviewed record IDs in commercial and noncommercial modes.
API response checks include all four delivery surfaces and negative checks for
changed text, revoked rights and expired review deadlines. Original frozen
rows and file hashes are reconciled after validation.

No production connection, deployment, key issuance, task-status update, or
activation of the frozen corpus is performed. Production release is a separate
operation and must not be inferred from local candidate publication tests.

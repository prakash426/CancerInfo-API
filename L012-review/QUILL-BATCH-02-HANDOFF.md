# Quill: retrieve L012 diagnosis and treatment breadth, batch 02

Execute only the 12 requests below, in G-DX-B and G-TX-B. This hand-off authorizes retrieval, separate evidence files and candidate review only. Do not change code, corpus/database, permissions, deployments, task statuses, planning files or earlier approved evidence.

## Inputs

Authoritative request scopes, acceptance tests, historical leads and restrictions:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/L012-RETRIEVAL-BATCH-PLAN.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/L012-RETRIEVAL-BATCH-PLAN.md`

Settled limits, reviews and companions:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/QUILL-L012-DECISIONS.md`

Batch 01 implementation results, for continuity only; do not reopen its four approved eligible texts:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/retrieval-batch-01/implementation/PUBLICATION-GATES.json`
`/Users/prakash/VS Code/CancerInfo-API/L012-review/retrieval-batch-01/nci-eligible-candidates/NCI-APPROVAL-PACKET.json`

## Exactly 12 requests

G-DX-B:

- SUP-010, Melanoma of skin: What melanoma biopsy pathway text exists?
- SUP-012, Malignant mesothelioma: What mesothelioma diagnostic modality text exists?
- SUP-014, Non-melanoma skin cancer: What NMSC biopsy pathway text exists?

G-TX-B:

- SUP-002, Colorectal Cancer: What colon and broader rectal treatment text exists?
- SUP-007, Lip and oral cavity cancer: What broader adult lip oral treatment text exists?
- SUP-009, Lung Cancer: What broader lung treatment text exists?
- SUP-011, Melanoma of skin: What broader melanoma treatment text exists?
- SUP-013, Non-Hodgkin lymphoma: What aggressive NHL treatment text exists?
- SUP-015, Non-melanoma skin cancer: What SCC treatment text exists?
- SUP-019, Major salivary gland cancer: What broader salivary treatment text exists?
- SUP-021, Thyroid cancer: What broader thyroid treatment text exists?
- SUP-024, Vaginal cancer: What broader vaginal treatment text exists?

## Retrieval and review

Use approved official routes in the plan. Historical links are unverified leads; check actual content and applicable exact-use restrictions. Shared pages may serve multiple requests, but preserve a separate acceptance result for every ID. Prioritize the three diagnosis requests, then the nine treatment requests. Do not silently extend to other RET or SUP requests.

Preserve every accepted primary, companion and limit. New evidence supplements missing breadth; it never widens an old passage's label. Maintain adult, cancer/subtype, histology, stage, modality and source-country boundaries. In particular: colon versus rectal versus anal; lip/oral versus pharyngeal/salivary; NSCLC versus SCLC; cutaneous versus ocular/mucosal melanoma; aggressive versus indolent NHL; SCC versus BCC; thyroid subtypes/stages. Childhood-only, metastatic or benign material cannot close an adult primary-malignant gap by implication.

SUP-002's WHO lead remains noncommercial-only and excluded from commercial use. Prefer suitable approved routes for the commercial offer; do not apply WHO permission to other sources or infer a new grant. NHS reuse conditions remain separate and unchanged. If rights cannot be resolved during retrieval, record them as unresolved rather than grant permission. Do not contact rights holders.

Make one bounded pass over the named routes per request. Previously reviewed boilerplate is not new evidence. Do not repeat closed archive checks or reopen the 29 replacements/five primary switches. If no adequate candidate is found, return a final honest gap with the next precise action; do not search indefinitely. Flag any contradiction with settled owner decisions immediately.

## Separate evidence output

Create only this new folder and its contents:
`/Users/prakash/VS Code/CancerInfo-API/L012-review/retrieval-batch-02/`

Save original relevant passages under `passages/`, unchanged as retrieved in a documented format. Preserve heading context, source qualifiers and original wording. Record excluded page sections, truncation, source errors, graphics/captions/video/third-party references and any markup processing. Do not overwrite batch 01 or create publication-ready cleaned versions in this task.

For every candidate record: request/candidate IDs, source and final URL, document title, heading/locator, retrieval timestamp, publisher date or explicitly unknown, passage path, exact SHA-256 and byte count, source family, scope labels, accepted limits, rights evidence/reference and unresolved conditions. Record every attempted route's outcome. Future fields without evidence stay unknown.

Read each complete candidate in context against its request's acceptance test. Return Suitable, Suitable with exact limits, Insufficient, or Unresolved, with reasons and remaining gaps. A content verdict is not an import or publication approval. Keep C07-R05/C22-R03 publication holds, C18-R05 pairing and the five already satisfied SUPs untouched.

## Finish

Save `BATCH-02-RESULTS.md` and `BATCH-02-EVIDENCE.json` in the new folder. Account for exactly the 12 listed request IDs, each once in the outcome ledger; multiple candidates or shared pages do not inflate request counts. Verify every saved passage hash/byte count and agreement between reports.

Return paths, 12 outcomes, exact limits, rights uncertainties and remaining gaps. Stop when all 12 have a disposition. No code, corpus, permission, deployment or task-status changes.

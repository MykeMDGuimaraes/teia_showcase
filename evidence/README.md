# Evidence register

**Source review date:** December 16, 2026.

The internal review enumerated 40 accessible repositories and inspected default-branch file trees for 35 non-empty repositories. Not every repository belongs to TEIA; review depth ranged from file-tree triage to selected code and CI examination. The versioned agent manifest contained 27 historical records (11 categorized internal, 16 categorized client agents). This is a document count, not live agent availability, deployment coverage, or customer count.

A private internal inventory retains source paths, revision references and CI run links. Those references are intentionally omitted in this publication-oriented repository to avoid exposing private infrastructure and access paths.

| Capability | Evidence observed | Claim boundary |
|---|---|---|
| Torre RevOps | TypeScript contracts, deterministic qualification, ingestion and CI (16 Dec) | Implementation and successful selected CI at that snapshot |
| Jhon | Runtime, permissions, evidence and Python/Node CI (16 Dec) | Runtime code and successful selected CI, not end-to-end mobile availability |
| SOL–Jhon | Persisted protocol, historical read-only execution documented, staging database CI (15 Dec) | Historical operation documented, no live retest |
| Governed engineering | Workflow, scripts, gates and repository tests | Autonomous launch paused per source README; restart unverified |
| Auditable GTM | Rule engine, hash-linked ledger, synthetic fixtures and CI (19 Nov) | Implementation and synthetic verification, no campaign outcomes |
| Communication infrastructure | Main CI for backend, frontend, SDK and browser checks (8 Dec) | Specific passing main snapshot; later recovery-branch checks failed |

No current production access, customer records, live runtime calls, independent security audit or new business impact measurements were used for this source review.

## Reproducible public evidence

Run the commands in [the demo](../demo/README.md). Its tests are independently executable, use synthetic inputs, and do not assert integration with the production systems. See [local verification](verification.md) for the execution recorded during portfolio assembly.

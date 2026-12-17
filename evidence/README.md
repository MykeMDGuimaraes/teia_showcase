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

## v2 review: wiki versus selected implementation

The internal platform documentation and methodology handout were compared to pinned default-branch snapshots of the platform, knowledge-schema repository and assistant runtime. Exact internal paths and revision IDs remain outside the showcase; no live wiki login or production database query was performed. The following are selected code-level findings, not a comprehensive repository audit.

| Subject | Source evidence reviewed | Verification and limitations |
|---|---|---|
| Knowledge semantics | Ontology v4: 17 classes, 10 named metrics, relation and certification definitions; validator and glossary generator; committed runtime glossary | Original generator check run locally against verified Git blobs: **out of sync (exit 1)**. Runtime Python CI passed; schema repository test code inspected, no corresponding successful CI run established. Internal notes not accessible through Git. |
| Multi-tenant agent provisioning | Historical pilot documentation; UI wizard, transactional creation migration, runtime contract, configuration endpoint, deterministic qualification, tenant-scoping migration | Primary-branch CI reported success for TypeScript, Vitest and Node workflow tests. Live provisioning, cross-tenant access and individual deployments not retested. |
| Customer health | Canonical metric specification; score reweighting, coverage and engagement migrations; confidence test source; UI and read endpoint; assistant canonical source and exception tests | Runtime default-branch Python and Node CI reported success. The dedicated database confidence suite was reviewed, not separately executed; the live database and metric configuration were not queried. |

The historical linked-knowledge visualization is not a current graph count or a literal edge-level proof. Its historical counts and internal business/customer examples are excluded from this publication-oriented draft. The freshness defect above is reproducible at the inspected snapshots, not a general claim about runtime uptime or every release. It has not been corrected in the private source systems.

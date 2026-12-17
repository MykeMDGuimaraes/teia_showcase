# Case 06 — Enterprise knowledge architecture

**Challenge:** How can specialized agents share a consistent vocabulary of projects, decisions, responsibilities and evidence without copying an entire organization's internal knowledge into every prompt?

## Design evolution

Historical internal documentation describes a linked knowledge base and the TEIA operating method. The implementation reviewed for v2 goes beyond hyperlinks: a versioned ontology defines concepts, allowed states, aliases, typed relationships, lineage, certification and named metrics. Knowledge is treated as a governed data model, not merely a collection of embeddings.

```mermaid
flowchart LR
  N["Structured notes"] --> V["Schema and validation"]
  O["Versioned ontology"] --> V
  O --> G["Glossary generator"]
  G --> A["Assistant vocabulary"]
  V --> M["Named metric definitions"]
  A --> T["Authorized tools for current facts"]
  V --> E["Provenance and certification"]
```

## Implementation evidence

- The ontology schema, version 4, defines 17 note classes and 10 named metrics. Class-specific statuses distinguish, for example, an active project from an accepted decision. Aliases and source-type mappings preserve compatibility with existing notes.
- Typed relations and provenance fields model dependencies, supersession, decision lineage and sources. Certification distinguishes a directly observed fact from a source-reported statement; additional confidence values express the agent's interpretation.
- A Python generator produces a compact schema-derived glossary for Jhon. The runtime loads it alongside its manually maintained vocabulary. Current-state questions still require authorized tool observations; the glossary itself is not a live database.
- The inspected validator test suite covers schema consistency, parsing, validation and metrics; the runtime test suite checks glossary loading and content constraints. The latter's default-branch Python suite reported success in CI on the reviewed revision.

## A real integration gap

During v2 assembly, the original generator's read-only check was executed locally against the exact versioned schema and the glossary committed in the runtime. The check returned exit code 1: the generated artifact was out of sync. This is a cross-repository freshness defect, even though the runtime CI suite passed. A schema change must be followed by regeneration and reviewed publication of its derived artifact. No source repositories were modified to resolve this finding.

A proposed improvement is a cross-repository freshness gate before release, with a pinned schema digest and regeneration check. It is not presented as an already deployed capability.

**What this demonstrates:** ontology-driven architecture, semantic interoperability, information stewardship, schema evolution, knowledge provenance and control of agent context.

**Claim boundary:** the internal note corpus was not accessible through Git, so current graph size, retrieval accuracy and production memory availability were not verified. The example does not claim a deployed GraphRAG engine, automatic knowledge extraction or comprehensive graph coverage.

**Try it:** the [synthetic knowledge and health demonstration](../demo/README.md) illustrates typed records, provenance-sensitive counts and deterministic scoring without requiring access to the internal knowledge base.

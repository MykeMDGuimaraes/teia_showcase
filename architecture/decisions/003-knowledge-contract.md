# ADR-003 — Separate semantic contracts from current facts

**Status:** Portfolio reconstruction of implemented design; freshness improvement proposed.

**Context:** Multiple tools, human-maintained notes and AI assistants can use different names or states for the same concept. Copying a whole corpus into prompts is neither a reliable schema nor current-state verification.

**Decision:** Maintain a versioned ontology with typed concepts, class-specific status, relationships, provenance and named metrics. Generate a compact vocabulary artifact for the runtime; query authorized tools for current state. Distinguish directly observed facts from source-reported statements and interpretations.

**Trade-off:** A derived vocabulary can lag behind its source schema. The local cross-repository generation check performed for v2 found such drift. A source fingerprint and release gate would make this contract independently checkable; that gate is a proposal, not a claimed production release.

**Consequences:** Stable language and reusable query semantics, with explicit migration and artifact-synchronization responsibility. No guarantee of factual correctness from a schema alone.

See [Case 06](../../cases/06-enterprise-knowledge-architecture.md).

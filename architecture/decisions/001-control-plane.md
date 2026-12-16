# ADR-001 — Separate the control plane from specialized runtimes

**Status:** documented architecture pattern; portfolio summary.

**Context:** agents are deployed through different frameworks, channels and owners. Centralizing every conversation in one runtime would couple business logic, providers, channels, data retention and deployment cadence.

**Decision:** manage agent identity, versioned configuration, authorization scopes and operational telemetry centrally while keeping bounded execution in specialized runtimes. Use explicit contracts between them.

**Alternatives considered for this portfolio explanation:**

- Fully monolithic execution: simpler initial deployment, higher coupling and migration cost.
- Fully independent bots: faster isolated experiments, weak fleet-level observability.
- Contract-based separation: allows runtime variety, requires schema compatibility, provenance and governance.

**Consequences:** runtime changes do not automatically redefine the business contract; backward compatibility and failure reporting become essential. Ownership and tenancy must be enforced server-side. A successful configuration request does not prove a downstream consumer used it.

**Verification:** the internal source review located typed agent/playbook schemas, a deterministic qualification engine and ingestion functions. The public demo illustrates a smaller contract and state machine; it does not include production endpoints.

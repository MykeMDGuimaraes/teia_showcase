# TEIA — Agentic Business Operations

**How business strategy becomes observable, governed execution across an AI-enabled organization.**

An architecture and product portfolio by **Maycon Guimarães**, based on the development of the DIA Solutions ecosystem.

TEIA combines a revenue lifecycle methodology, specialized AI agents, a multi-tenant operations control plane, and an engineering delivery system that keeps people accountable for decisions and external effects. It is not a single chatbot or a single monolithic agent.

> **Portfolio scope:** This repository contains a curated architecture narrative and original, standalone demonstrations with synthetic data. Production source code, client data, credentials, live configurations and proprietary prompts are intentionally excluded. The demonstrations illustrate design principles; they are not production implementations or claims of business results.

## Architecture at a glance

```mermaid
flowchart TB
    H["Human leadership<br/>strategy · scope · approval"]
    subgraph CTRL["Management and control"]
      T["Torre RevOps<br/>contracts · telemetry · health"]
      S["SOL<br/>executive planning"]
      J["Jhon / OP0<br/>operational coordination"]
    end
    subgraph RUN["Specialized execution"]
      A["Revenue operators<br/>OP1–OP7"]
      D["Deterministic engines<br/>rules · evidence · decisions"]
      M["Communication adapters<br/>authorized channels"]
    end
    F["Governed engineering<br/>specifications · tests · review"]
    H --> T
    H --> S
    H --> F
    S <-->|"operations spine"| J
    T <-->|"agent contracts / telemetry"| A
    A --> D
    A --> M
    D --> T
    J -.->|"authorized observations"| RUN
    F -.->|"reviewed releases"| CTRL
```

This is a conceptual system map. It groups responsibilities and interface patterns; it does not assert that every illustrated link is running today.

## A methodology, not just an agent catalog

| Phase | Patron | Business outcome |
|:--|:--|:--|
| OP1 | Apolo | Discovery |
| OP2 | Atena | Engagement and qualification |
| OP3 | Hermes | Conversion |
| OP4 | Héstia | Onboarding |
| OP5 | Hefesto | Delivery and impact |
| OP6 | Hera | Retention |
| OP7 | Zeus | Expansion |

OP0 (Jhon) supports the cross-cutting operational layer. The patrons designate business responsibilities, not a claim that all seven phases currently have autonomous production agents. The personal career assistant Hermes is separate from the business phase.

[Explore the revenue lifecycle](architecture/revenue-lifecycle.md) · [Read the system architecture](architecture/system-overview.md)

## Selected engineering cases

| Case | Engineering question | Evidence level |
|---|---|---|
| [Torre RevOps](cases/01-revops-control-plane.md) | How can heterogeneous agent runtimes be configured and observed through one control plane? | Versioned implementation; CI observed |
| [Jhon](cases/02-jhon-operational-assistant.md) | How can a cross-functional assistant distinguish conversation, evidence and authorized action? | Runtime implementation; CI observed |
| [SOL ↔ Jhon Operations Spine](cases/03-sol-jhon-operations-spine.md) | How can two systems exchange work and verifiable evidence without transferring authority? | Implemented protocol; historical executed cycle documented |
| [Governed agentic engineering](cases/04-governed-agentic-engineering.md) | How do planning, implementation, QA, cost controls and human review coexist? | Implemented pipeline; autonomous execution paused in source documentation |
| [Auditable agentic GTM](cases/05-auditable-gtm.md) | How can commercial actions remain attributable, idempotent and permission-bound? | Implemented rule engine; synthetic scenarios and CI observed |

Evidence is time-bounded. See the [evidence register](evidence/README.md) for what was reviewed and what is not claimed.

## Run the reference demonstration

Python 3.11+; standard library only. No network, credentials, LLM or cloud account needed.

```bash
python -m demo.scenario
python -m unittest discover -s tests -v
```

The demo combines deterministic qualification, exact-content approval, tenant-scoped authority, a tamper-evident event chain, idempotency and reconciliation of an uncertain effect. All inputs and destinations are fictional. [Demo specification and limitations](demo/README.md).

## Design principles

- **Business outcomes first:** an agent has a defined scope, handoff and consumer.
- **Models propose; policy decides:** deterministic validation and explicit approval control consequential actions.
- **Configuration is a contract:** interfaces, identities and states are versioned.
- **Observed is not achieved:** distinguish an implementation, a successful test, a live deployment and a measured outcome.
- **Human accountability:** scoped authority, visible refusals, reviewable changes, and ownership of external effects.

[Governance and publication boundary](governance/README.md) · [Contribution and attribution](CONTRIBUTIONS.md)


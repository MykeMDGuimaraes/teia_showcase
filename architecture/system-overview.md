# System architecture

## Problem and product boundary

A heterogeneous stack of assistants, business automations and customer-facing applications needs shared operational visibility without forcing every runtime into the same framework. TEIA is the business methodology; Torre RevOps, Jhon, SOL and the engineering system implement different parts of the operating model.

## Responsibilities

| Layer | Responsibility | Not its responsibility |
|---|---|---|
| Human leadership | Scope, authorization, prioritization, business outcome | Delegate accountability to the model |
| Torre RevOps | Agent registry, typed configuration, ingestion, telemetry, analytical findings | Directly become every external agent runtime |
| Jhon (OP0) | Operational coordination, context, scoped tools, evidence and alerts | Own all decisions or bypass specialized responsibilities |
| SOL | Executive planning and movement proposals | Unilaterally write into downstream systems |
| Specialized runtimes | Execute their bounded role in a customer or operational journey | Access another tenant's context by default |
| Governed engineering | Specifications, deterministic checks, review and releases | Treat generated code or a draft PR as a production release |

## Control plane and data plane

```mermaid
sequenceDiagram
    participant T as Control plane
    participant R as Specialized runtime
    participant P as Deterministic policy
    participant L as Evidence / telemetry
    R->>T: Request authorized agent configuration
    T-->>R: Versioned capability and scope contract
    R->>P: Proposed decision and structured facts
    P-->>R: Allow, decline, or request human approval
    R->>L: Report observed event and provenance
    L->>T: Derive operational view
```

The production architecture documents a multi-tenant, multi-tier ownership model spanning platform, operator and client organizations. Configuration and telemetry are separate from conversation or workflow execution. Contracts describe identity, business jurisdiction, provider/runtime, integration and playbook; deterministic stage transitions prevent the language model from being the sole authority for qualification. These are documented architecture and selected code properties, not a blanket assertion that every integration has been deployed.

## Stack found in the reviewed source

React, TypeScript, Vite, Zod, Supabase/PostgreSQL and Deno Edge Functions; Python, FastAPI, LangGraph, n8n, MCP; an Android interface using Capacitor and native Java; and separate cloud deployment configurations. These technologies appear across different components rather than a single mandatory runtime.

## Trust boundaries

External messages, model responses and tool output are untrusted inputs. Each action needs an independently evaluated authorization decision. A control-plane request must not allow a caller to choose its own tenant or privileges. Unknown outcomes must be reconciled, not retried blindly. Published evidence must not contain live identifiers, credentials, customer records or raw logs.

## Decision records

- [ADR-001: control plane and runtime separation](decisions/001-control-plane.md)
- [ADR-002: event evidence and uncertain effects](decisions/002-evidence.md)

The diagrams and ADRs are curated explanations of architectural patterns, not copies of internal design documents.

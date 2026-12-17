# Case 07 — Productizing a multi-tenant agent platform

**Challenge:** How can a successful agent implementation become a repeatable product for another business without turning each deployment into a bespoke integration?

Case 01 explains the control plane. This case focuses on provisioning, contract validation, reuse and tenant boundaries.

## From pilot to repeatable provisioning

The historical platform wiki described a pilot using shared application and platform schemas plus a separate tenant schema, bridged by explicit database RPCs. Its Maestro pattern routed specialized subagents according to a nine-state lead lifecycle, with configurable role prompts and a five-touch cadence. The pilot described acquisition, conversion, retention, expansion and reactivation as five vertical business roles. These were pilot-specific choices, not universal platform requirements or evidence of current live deployment.

The reviewed implementation evolves this into a configuration-first product:

| Historical pilot pattern | Versioned implementation inspected for v2 |
|---|---|
| Repeat a customer setup playbook | Agent creation wizard and conversational configuration proposal |
| Reuse role prompts and lifecycle workflows | Templates, versioned structured contracts and prompt configuration |
| Manually define integration readiness | Transactional provisioning with initial pending integration status |
| Gate a handoff by lead evidence | Deterministic qualification with minimum collected slots and handoff intent |
| Bridge tenant schemas to shared views | Scoped authorization inside database RPCs; runtime token resolves to its own agent |

```mermaid
flowchart LR
  U["Operator / product owner"] --> S["Template or new specification"]
  S --> R["Validated provisioning"]
  R --> P["Pending integration"]
  P --> C["Authorized runtime configuration"]
  C --> Q["Deterministic playbook"]
  Q --> V["Telemetry and acceptance evidence"]
  V -.-> H["Human readiness decision"]
```

## Engineering evidence

- A typed configuration schema models agent identity, TEIA role, jurisdiction, provider, integration mode, status and declared feeds. The qualification engine computes stage independently of language-model reasoning.
- The creation wizard calls a transactional database routine. The reviewed migration validates organization, type, templates and feed references; it creates an agent with pending integration, not an assumed operating service.
- The configuration endpoint resolves a hashed opaque credential to its agent identity before reading configuration. A feature flag introduces owner-adjustable prompt assembly while retaining the original response shape for agents not using the feature.
- A tenant-scoping migration adds authorization to a specific pilot's cross-schema RPCs after a role-only authorization gap was identified. It exemplifies a targeted boundary improvement, not certification of all tenants.
- The inspected source contains configuration, qualification and owner-mode tests; the selected primary-branch TypeScript, Vitest and Node workflow completed successfully. No provisioning or tenant penetration test was run against a live environment for this portfolio.

## Product operating model

A reusable onboarding checklist, adapted from the historical wiki, is: agree scope and accountable owner; select or design a template; establish customer boundaries; configure integrations; prepare approved data; run a dry scenario; obtain customer readiness acceptance; activate only under the applicable release process. This is an operational playbook, not an end-to-end automated deployment claim.

The five pilot vertical roles are distinct from the seven TEIA business phases. A platform can implement a subset of the methodology without requiring one autonomous agent for every phase.

**What this demonstrates:** productization, platform contracts, provisioning lifecycle, tenant-aware design, backward-compatible configuration and repeatable delivery.

**Claim boundary:** no new customer was provisioned, no live token or external channel was used, and deployment coverage and time-to-value remain unmeasured.

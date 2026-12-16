# Case 04 — Governed agentic engineering

**Challenge:** use models to contribute to software delivery without assuming generated code is correct, cheap or authorized to reach production.

**Design:** a PRD becomes a specification, plan, task contracts and a draft pull request through specialized engineering roles. Deterministic launch checks, budget accounting, review and escalation complement probabilistic implementation. The human owner decides release and deployment.

```mermaid
flowchart TD
 P["Product requirement"] --> L["Tech lead: specification and contracts"]
 L --> Q{"Preflight / review"}
 Q -->|Pass| D["Implementation"]
 Q -->|Fail| STOP["Stop with reason"]
 D --> A{"QA and deterministic checks"}
 A -->|Pass| PR["Draft pull request"]
 A -->|Fail| E["Bounded escalation"]
 E --> A
 PR --> H{"Human decision"}
 H -->|Approved| REL["Separate deployment"]
 H -->|Not approved| HOLD["Hold"]
```

**Engineering evidence:** versioned workflow, roles, gate scripts and tests exist in the governance repository. Historical model-routing and supervised engineering experiments are documented. The factory README states the autonomous execution path was paused from November 4, 2026 pending readiness gates; its current unrestricted restart is not verified.

**Product leadership decision:** readiness is a business and risk decision, not a metric of agent enthusiasm. Suspending automation until gates are satisfied is part of the case, not something to hide.

**What is not claimed:** a currently running autonomous development factory, zero human intervention, production delivery throughput, or cost savings.

**Transferable skills:** systems design, product requirements, engineering governance, quality gates, model routing, cost controls, incident-aware delivery and review.

# Case 05 — Auditable agentic GTM

**Challenge:** generate qualified commercial activity while preventing unauthorized or duplicate actions.

**Design:** a specialized rule engine evaluates whether a synthetic account is in scope, checks manifesto and approval constraints, and records a decision with reasons. Human approval must be bound to the actual content; a suppression decision must be respected at execution time. The ledger records attempts, receipts and reconciliation, while separately stored personal information can be handled under retention policy.

**Engineering evidence:** the source snapshot contained a TypeScript rule engine, hash-linked ledger, synthetic fixtures and tests. The main branch typecheck, test and build workflow completed successfully on November 19, 2026. Its business manifesto was documented as a draft; the pilot's actual commercial launch, contact outcomes and conversion metrics were not verified.

## What the original reference demo illustrates

| Scenario | Expected behavior |
|---|---|
| Approved intent | Exactly one simulated external effect and a matching receipt |
| Edited content | Reapproval required; no effect |
| Suppressed account | Execution denied; no effect |
| Unknown delivery | No automatic repeat; explicit reconciliation |
| Wrong organization | Denial outside the scoped tenant |

These cases show why an agent can be useful without giving a model unrestricted authority over the business. The demonstration is entirely synthetic and local.

# Case 03 — SOL ↔ Jhon: durable operations spine

**Challenge:** connect planning and execution across systems without a shared agent being able to rewrite the other's authoritative state.

**Design:** SOL proposes an observation, a durable outbox carries a versioned command, an authorized Jhon runtime observes the scoped external object, and the result returns as structured evidence. The originator remains the authority for the cycle. Authorization is revalidated at effect time; retries and callbacks are distinguished from new work.

```mermaid
sequenceDiagram
    participant S as SOL / originator
    participant O as Outbox and authorization
    participant J as Jhon / observer
    participant X as Scoped external system
    S->>O: Persist proposed movement
    O->>J: Authenticated, idempotent handoff
    J-->>O: Accepted receipt
    J->>O: Revalidate scope
    alt Allowed
      J->>X: Read authorized observation
      X-->>J: Evidence
      J-->>S: Return evidence
      S->>S: Review movement
    else Denied or uncertain
      J-->>S: Exception; no silent success
    end
```

**Engineering evidence:** both source repositories contain the protocol and operational code. The FastWay source documentation records an executed read-only cycle with delivered handoff and a returned evidence state. Runtime CI and staging database-test workflow results were successful in December. That historical record is not a live end-to-end retest today.

**Trade-off:** more persisted states and explicit failure handling, in exchange for stronger boundaries and recoverability. A delivery acknowledgement is not completion of a strategic outcome.

**Public demonstration:** the independent [demo](../demo/README.md) models intent, authorization, receipt and reconciliation. Its simulated external effect is an illustration of control logic, not a copy of the actual read-only protocol.

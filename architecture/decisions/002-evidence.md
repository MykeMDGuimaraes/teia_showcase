# ADR-002 — Evidence before declaring effect

**Status:** documented architecture pattern; portfolio summary.

**Context:** delivery systems can time out after an external side effect has happened. A positive API response may establish acceptance without establishing customer impact. Replaying an ambiguous operation risks duplication.

**Decision:** tie effects to immutable intent, authorization scope, an idempotency key and a recorded outcome. Treat uncertain delivery as its own state, requiring an authoritative reconciliation before another attempt.

**Consequences:** extra state and verification work, but better attribution and recoverability. Repeated inputs need stable fingerprints; authorization must be reconsidered before material action; event reports should distinguish operational observations from externally confirmed outcomes.

**Trade-off:** an append-only hash chain detects accidental or unauthorized rewrites given a trusted checkpoint; it is not a signature, independent timestamp service or substitute for durable storage and access control.

**Verification:** a durable operations spine and auditable GTM rule engine appear in the reviewed source. The local demonstration reproduces the approach using only fictional data and an in-memory destination.

# Reference demonstration

This minimal Python reference is deliberately independent from the production TEIA repositories. All facts, tenants, account names, messages, approvals and destination receipts are fictional.

## Run

```bash
python -m demo.scenario
python -m demo.intelligence_scenario
python -m unittest discover -s tests -v
```

The scenario returns JSON showing what happens under six conditions:

1. Valid facts progress a lead from discovery to qualified.
2. Approved immutable intent results in a single simulated effect.
3. Resubmitting the same intent returns its existing receipt.
4. Editing approved content or suppressing the account denies a new effect.
5. A timeout after an effect leaves the operation unknown; retry cannot send it again.
6. A reconciliation query returns the authoritative simulated receipt.

The model is intentionally small: an in-memory ledger, one process, simple tenant grants and a mock recipient. There is no real network, no LLM, no persistent authentication, no concurrency control, no delivery service and no production credentials. Hash chaining is not cryptographic authentication. Do not deploy this as an authorization gateway.

The tests include negative cases for tenant mismatch, missing approval, edited content, revoked authority, suppression, recovery, replay, reconciliation, and event-chain tampering.

## v2: reference knowledge and health model

The second scenario prints four illustrative health snapshots (no data, perfect but partial satisfaction, two measured pillars and measured zero) and a provenance-sensitive count of fictional active projects. The scoring example uses the weights and coverage threshold described in [Case 08](../cases/08-customer-lifecycle-intelligence.md), classifies the underlying score before rounding and rejects invalid values. The knowledge model uses a deliberately small original subset of record classes and relationship types to distinguish catalogued claims from directly observed records.

The model assumes its synthetic inputs have already passed measurement eligibility and identity checks. It is not a production implementation of the upstream score engine or the complete ontology. It does not validate whether evidence sources actually prove a fact, implement retrieval, persist a graph, authorize access, calculate upstream KPIs or send alerts. The records, measurements and provenance labels are illustrative, not customer results.

The v2 tests cover missing-versus-zero, partial coverage, classification boundaries, invalid measures, record identity, class-specific state, provenance and relation consistency. Both demos work offline with the Python standard library.

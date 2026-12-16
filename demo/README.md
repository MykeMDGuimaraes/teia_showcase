# Reference demonstration

This minimal Python reference is deliberately independent from the production TEIA repositories. All facts, tenants, account names, messages, approvals and destination receipts are fictional.

## Run

```bash
python -m demo.scenario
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

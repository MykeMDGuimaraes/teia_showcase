# Local demo verification

**Execution date:** December 16, 2026. Python 3.12.16. No production access.

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python -m demo.scenario
```

Actual local test summary:

```text
Ran 17 tests
OK
```

The reference scenario produced the following results:

| Check | Observed |
|---|---|
| Approved intent | Confirmed |
| Replay | Existing receipt |
| Changed content | Denied |
| Suppression | Denied |
| Delivery timeout | Unknown |
| Retry after timeout | Reconciliation required |
| Reconciliation | Confirmed |
| Simulated attempts | 2 |
| Distinct simulated effects | 2 |
| Ledger events | 10 |
| Ledger verification | true |

These are results of the independent example, not tests of private production systems.

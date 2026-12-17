# Local demo verification

**Execution date:** December 16, 2026. Python 3.12.16 (local runner). No production access.

Run from the repository root:

```bash
python -m unittest discover -s tests -v
python -m demo.scenario
python -m demo.intelligence_scenario
```

Actual local test summary:

```text
Ran 34 tests
OK
```

The original 17 tests and 17 additional v2 tests passed. The v1 reference scenario produced the following results:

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

## v2 scenario (local execution)

| Input | Score | Coverage | Status |
|---|---:|---:|---|
| No measured pillar | — | 0% | no_data |
| Satisfaction = 100 only | 100.00 | 30% | partial |
| Engagement = 90; impact = 69 | 81.00 | 70% | healthy |
| All three explicitly measured at zero | 0.00 | 100% | critical |

The fictional knowledge snapshot returned two catalogued active projects, one directly observed and one with a different certification. A third record represents the decision linked to a project.

## Separate source verification

The ontology, generator and generated glossary were retrieved from their pinned Git snapshots and their Git blob SHA-1 values matched the downloaded bytes. Running the generator's existing `--check` against the committed glossary in an isolated temporary directory produced exit code 1 (outdated). This is recorded as a cross-repository integration gap, not as a test failure in the 34 showcase tests.

No private source code, actual note instances or operational measurements are included in these examples.

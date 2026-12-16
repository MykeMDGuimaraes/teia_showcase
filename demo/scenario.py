"""Run the reference scenario locally with completely invented entities."""
from dataclasses import asdict, replace
import json

from .engine import Engine, Facts, Intent, Policy, SimulatedDestination, qualification


def build_scenario() -> dict:
    policy = Policy()
    for actor, capability in [("reviewer", "approve"), ("worker", "execute"), ("worker", "reconcile")]:
        policy.grant("fictional-org", actor, capability)
    destination = SimulatedDestination()
    engine = Engine(policy, destination)
    first = Intent("fictional-org", "demo-001", "alpha.example", "Synthetic proposal A")
    second = Intent("fictional-org", "demo-002", "beta.example", "Synthetic proposal B")
    third = Intent("fictional-org", "demo-003", "gamma.example", "Synthetic proposal C")
    one = engine.approve(first, actor="reviewer")
    two = engine.approve(second, actor="reviewer")
    three = engine.approve(third, actor="reviewer")
    results = {
        "approved": engine.execute(first, actor="worker", approval=one),
        "replay": engine.execute(first, actor="worker", approval=one),
        "changed_content": engine.execute(replace(second, content="Edited proposal"), actor="worker", approval=two),
    }
    policy.suppressed.add(("fictional-org", "beta.example"))
    results["suppressed"] = engine.execute(second, actor="worker", approval=two)
    results["unknown_delivery"] = engine.execute(third, actor="worker", approval=three, lose_ack=True)
    results["retry_blocked"] = engine.execute(third, actor="worker", approval=three)
    results["reconciled"] = engine.reconcile(third, actor="worker")
    return {
        "disclaimer": "Synthetic local demonstration only; not production evidence.",
        "qualification": [qualification(Facts(False, False, False)), qualification(Facts(True, True, True))],
        "results": {name: asdict(result) for name, result in results.items()},
        "simulated_delivery_attempts": destination.attempts,
        "distinct_simulated_effects": len(destination.receipts),
        "ledger_events": len(engine.ledger.events),
        "ledger_verified": engine.ledger.verify(),
    }


if __name__ == "__main__":
    print(json.dumps(build_scenario(), indent=2))

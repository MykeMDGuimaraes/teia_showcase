from dataclasses import replace
import unittest

from demo.engine import Approval, Engine, Facts, Intent, Ledger, Policy, SimulatedDestination, qualification
from demo.scenario import build_scenario


class TestEngine(unittest.TestCase):
    def setUp(self):
        self.policy = Policy()
        for actor, capability in [("reviewer", "approve"), ("worker", "execute"), ("worker", "reconcile")]:
            self.policy.grant("org-a", actor, capability)
        self.destination = SimulatedDestination()
        self.engine = Engine(self.policy, self.destination)
        self.intent = Intent("org-a", "intent-1", "alpha.example", "Synthetic proposal")

    def approve(self):
        return self.engine.approve(self.intent, actor="reviewer")

    def execute(self, approval=None, **kwargs):
        return self.engine.execute(self.intent, actor="worker", approval=approval, **kwargs)

    def test_qualification_requires_explicit_facts(self):
        self.assertEqual(qualification(Facts(False, True, True)), "discovery")
        self.assertEqual(qualification(Facts(True, True, False)), "engagement")
        self.assertEqual(qualification(Facts(True, True, True)), "qualified")

    def test_grant_scope_denies_cross_tenant_operation(self):
        foreign = replace(self.intent, organization="org-b")
        self.assertEqual(self.engine.execute(foreign, actor="worker").reason, "scope_mismatch")
        self.assertEqual(self.destination.attempts, 0)

    def test_approval_actor_must_be_authorized(self):
        with self.assertRaises(PermissionError):
            self.engine.approve(self.intent, actor="worker")

    def test_approval_is_required(self):
        self.assertEqual(self.execute().reason, "approval_required")
        self.assertEqual(self.destination.attempts, 0)

    def test_fabricated_approval_is_rejected(self):
        fake = Approval("org-a", self.intent.fingerprint, "reviewer")
        self.assertEqual(self.execute(fake).reason, "approval_required")

    def test_approval_is_bound_to_exact_content(self):
        approval = self.approve()
        edited = replace(self.intent, content="Changed")
        self.assertEqual(self.engine.execute(edited, actor="worker", approval=approval).reason, "approval_required")
        self.assertEqual(self.destination.attempts, 0)

    def test_revoked_approval_is_revalidated(self):
        approval = self.approve()
        self.policy.revoke("org-a", "reviewer", "approve")
        self.assertEqual(self.execute(approval).reason, "approval_required")

    def test_revoked_executor_grant_denies(self):
        approval = self.approve()
        self.policy.revoke("org-a", "worker", "execute")
        self.assertEqual(self.execute(approval).reason, "scope_mismatch")

    def test_suppression_after_approval_is_enforced(self):
        approval = self.approve()
        self.policy.suppressed.add(("org-a", "alpha.example"))
        self.assertEqual(self.execute(approval).reason, "suppressed_account")
        self.assertEqual(self.destination.attempts, 0)

    def test_positive_confirmation_and_idempotent_replay(self):
        approval = self.approve()
        first, repeat = self.execute(approval), self.execute(approval)
        self.assertEqual(first.state, "confirmed")
        self.assertEqual(first.receipt_id, repeat.receipt_id)
        self.assertEqual(repeat.reason, "existing_receipt")
        self.assertEqual(self.destination.attempts, 1)
        self.assertTrue(self.engine.ledger.verify())

    def test_same_id_different_intent_conflicts(self):
        self.execute(self.approve())
        changed = replace(self.intent, content="Other message")
        self.assertEqual(self.engine.execute(changed, actor="worker").reason, "intent_conflict")
        self.assertEqual(self.destination.attempts, 1)

    def test_unknown_effect_not_retried_and_reconciles(self):
        approval = self.approve()
        self.assertEqual(self.execute(approval, lose_ack=True).state, "unknown")
        self.assertEqual(self.execute(approval).reason, "reconciliation_required")
        self.assertEqual(self.destination.attempts, 1)
        self.assertEqual(self.engine.reconcile(self.intent, actor="worker").reason, "reconciled")
        self.assertEqual(self.destination.attempts, 1)

    def test_reconciliation_requires_capability(self):
        self.execute(self.approve(), lose_ack=True)
        self.assertEqual(self.engine.reconcile(self.intent, actor="reviewer").reason, "scope_mismatch")

    def test_missing_receipt_does_not_claim_success_or_retry(self):
        approval = self.approve()
        self.execute(approval, lose_ack=True)
        del self.destination.receipts[self.intent.key]
        self.assertEqual(self.engine.reconcile(self.intent, actor="worker").state, "unknown")
        self.assertEqual(self.execute(approval).state, "unknown")
        self.assertEqual(self.destination.attempts, 1)

    def test_ledger_detects_event_mutation(self):
        ledger = Ledger()
        ledger.append("first", {"synthetic": True})
        ledger.append("second", {"synthetic": True})
        self.assertTrue(ledger.verify())
        ledger.events[0] = replace(ledger.events[0], body='{"synthetic":false}')
        self.assertFalse(ledger.verify())

    def test_ledger_detects_reordering(self):
        ledger = Ledger()
        ledger.append("first", {})
        ledger.append("second", {})
        ledger.events.reverse()
        self.assertFalse(ledger.verify())

    def test_full_scenario_has_two_effects_and_valid_ledger(self):
        report = build_scenario()
        self.assertEqual(report["distinct_simulated_effects"], 2)
        self.assertEqual(report["simulated_delivery_attempts"], 2)
        self.assertTrue(report["ledger_verified"])


if __name__ == "__main__":
    unittest.main()

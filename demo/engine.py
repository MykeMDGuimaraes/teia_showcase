"""Synthetic reference model. No external I/O or production integration."""
from __future__ import annotations

from dataclasses import dataclass, asdict
from hashlib import sha256
import json
from typing import Any


def canonical(value: Any) -> str:
    return json.dumps(value, sort_keys=True, separators=(",", ":"), ensure_ascii=False)


def digest(value: Any) -> str:
    return sha256(canonical(value).encode("utf-8")).hexdigest()


@dataclass(frozen=True)
class Facts:
    identified: bool
    problem_confirmed: bool
    contact_permission: bool


def qualification(facts: Facts) -> str:
    """The illustrative phase is derived from evidence, not a model label."""
    if not facts.identified:
        return "discovery"
    if facts.problem_confirmed and facts.contact_permission:
        return "qualified"
    return "engagement"


@dataclass(frozen=True)
class Intent:
    organization: str
    intent_id: str
    account: str
    content: str

    @property
    def fingerprint(self) -> str:
        return digest(asdict(self))

    @property
    def key(self) -> tuple[str, str]:
        return self.organization, self.intent_id


@dataclass(frozen=True)
class Approval:
    organization: str
    fingerprint: str
    approver: str


@dataclass(frozen=True)
class Event:
    number: int
    kind: str
    body: str
    previous: str
    hash: str


class Ledger:
    def __init__(self) -> None:
        self.events: list[Event] = []

    def append(self, kind: str, body: dict[str, Any]) -> Event:
        number = len(self.events) + 1
        previous = self.events[-1].hash if self.events else "GENESIS"
        frozen_body = canonical(body)
        item = Event(number, kind, frozen_body, previous,
                     digest([number, kind, frozen_body, previous]))
        self.events.append(item)
        return item

    def verify(self) -> bool:
        previous = "GENESIS"
        for number, event in enumerate(self.events, 1):
            if event.number != number or event.previous != previous:
                return False
            if event.hash != digest([number, event.kind, event.body, previous]):
                return False
            previous = event.hash
        return True


class Policy:
    """Illustrative tenant-scoped roles; not real authentication."""
    def __init__(self) -> None:
        self.grants: set[tuple[str, str, str]] = set()
        self.suppressed: set[tuple[str, str]] = set()

    def grant(self, organization: str, actor: str, capability: str) -> None:
        self.grants.add((organization, actor, capability))

    def revoke(self, organization: str, actor: str, capability: str) -> None:
        self.grants.discard((organization, actor, capability))

    def allowed(self, organization: str, actor: str, capability: str) -> bool:
        return (organization, actor, capability) in self.grants


class DeliveryUnknown(RuntimeError):
    pass


@dataclass(frozen=True)
class Receipt:
    fingerprint: str
    receipt_id: str


class SimulatedDestination:
    """An in-memory recipient using the intent key to deduplicate effects."""
    def __init__(self) -> None:
        self.receipts: dict[tuple[str, str], Receipt] = {}
        self.attempts = 0

    def deliver(self, intent: Intent, *, lose_ack: bool = False) -> Receipt:
        self.attempts += 1
        prior = self.receipts.get(intent.key)
        if prior:
            if prior.fingerprint != intent.fingerprint:
                raise ValueError("Conflicting destination intent")
            return prior
        receipt = Receipt(intent.fingerprint, f"synthetic-receipt-{len(self.receipts) + 1}")
        self.receipts[intent.key] = receipt
        if lose_ack:
            raise DeliveryUnknown("Simulated timeout after effect")
        return receipt

    def lookup(self, intent: Intent) -> Receipt | None:
        return self.receipts.get(intent.key)


@dataclass(frozen=True)
class Result:
    state: str
    reason: str
    receipt_id: str | None = None


@dataclass(frozen=True)
class Attempt:
    fingerprint: str
    state: str
    receipt_id: str | None = None


class Engine:
    def __init__(self, policy: Policy, destination: SimulatedDestination,
                 ledger: Ledger | None = None) -> None:
        self.policy = policy
        self.destination = destination
        self.ledger = ledger if ledger is not None else Ledger()
        self.approvals: set[Approval] = set()
        self.attempts: dict[tuple[str, str], Attempt] = {}

    def _record(self, kind: str, intent: Intent, **extra: Any) -> None:
        # No message body in the event log: only a synthetic scoped identifier and digest.
        self.ledger.append(kind, {
            "organization": intent.organization,
            "intent_id": intent.intent_id,
            "fingerprint": intent.fingerprint,
            **extra,
        })

    def approve(self, intent: Intent, *, actor: str) -> Approval:
        if not self.policy.allowed(intent.organization, actor, "approve"):
            raise PermissionError("Actor has no approval capability in this organization")
        approval = Approval(intent.organization, intent.fingerprint, actor)
        self.approvals.add(approval)
        self._record("approval_recorded", intent)
        return approval

    def execute(self, intent: Intent, *, actor: str,
                approval: Approval | None = None, lose_ack: bool = False) -> Result:
        if not self.policy.allowed(intent.organization, actor, "execute"):
            return Result("denied", "scope_mismatch")
        prior = self.attempts.get(intent.key)
        if prior:
            if prior.fingerprint != intent.fingerprint:
                return Result("denied", "intent_conflict")
            if prior.state == "confirmed":
                return Result("confirmed", "existing_receipt", prior.receipt_id)
            return Result("unknown", "reconciliation_required")
        if (intent.organization, intent.account) in self.policy.suppressed:
            self._record("effect_denied", intent, reason="suppressed_account")
            return Result("denied", "suppressed_account")
        if (
            approval is None
            or approval not in self.approvals
            or approval.organization != intent.organization
            or approval.fingerprint != intent.fingerprint
            or not self.policy.allowed(intent.organization, approval.approver, "approve")
        ):
            self._record("effect_denied", intent, reason="approval_required")
            return Result("denied", "approval_required")
        self.attempts[intent.key] = Attempt(intent.fingerprint, "unknown")
        self._record("effect_attempted", intent)
        try:
            receipt = self.destination.deliver(intent, lose_ack=lose_ack)
        except DeliveryUnknown:
            self._record("effect_unknown", intent)
            return Result("unknown", "reconciliation_required")
        return self._confirm(intent, receipt, "delivery_confirmed")

    def _confirm(self, intent: Intent, receipt: Receipt, reason: str) -> Result:
        if receipt.fingerprint != intent.fingerprint:
            self._record("receipt_mismatch", intent)
            return Result("unknown", "receipt_mismatch")
        self.attempts[intent.key] = Attempt(intent.fingerprint, "confirmed", receipt.receipt_id)
        self._record("effect_confirmed", intent, receipt_id=receipt.receipt_id)
        return Result("confirmed", reason, receipt.receipt_id)

    def reconcile(self, intent: Intent, *, actor: str) -> Result:
        if not self.policy.allowed(intent.organization, actor, "reconcile"):
            return Result("denied", "scope_mismatch")
        prior = self.attempts.get(intent.key)
        if not prior or prior.fingerprint != intent.fingerprint:
            return Result("denied", "unknown_intent")
        if prior.state == "confirmed":
            return Result("confirmed", "existing_receipt", prior.receipt_id)
        receipt = self.destination.lookup(intent)
        if receipt is None:
            self._record("reconciliation_pending", intent)
            return Result("unknown", "receipt_not_found")
        return self._confirm(intent, receipt, "reconciled")

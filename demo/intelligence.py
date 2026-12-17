"""Independent, synthetic examples of evidence-aware intelligence."""
from dataclasses import dataclass
from decimal import Decimal, ROUND_HALF_UP
from typing import Literal

WEIGHTS = {"engagement": 40, "satisfaction": 30, "impact": 30}


@dataclass(frozen=True)
class Health:
    score: Decimal | None
    coverage: int
    status: str
    missing: tuple[str, ...]


def health(pillars: dict[str, int | float | Decimal | None]) -> Health:
    """Partial-data scoring, after (not instead of) upstream eligibility checks."""
    if set(pillars) - WEIGHTS.keys():
        raise ValueError("unknown pillar")
    observed = {}
    for name in WEIGHTS:
        value = pillars.get(name)
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, (int, float, Decimal)):
            raise ValueError("pillar must be numeric or missing")
        number = Decimal(str(value))
        if not number.is_finite() or not 0 <= number <= 100:
            raise ValueError("pillar must be finite and between 0 and 100")
        observed[name] = number
    missing = tuple(name for name in WEIGHTS if name not in observed)
    coverage = sum(WEIGHTS[name] for name in observed)
    if not coverage:
        return Health(None, 0, "no_data", missing)
    raw = sum(WEIGHTS[name] * value for name, value in observed.items()) / coverage
    if coverage < 50:
        status = "partial"
    else:
        status = next(label for threshold, label in
                      [(80, "healthy"), (60, "attention"), (40, "risk"), (0, "critical")]
                      if raw >= threshold)
    return Health(raw.quantize(Decimal(".01"), rounding=ROUND_HALF_UP),
                  coverage, status, missing)


# Deliberately small, original vocabulary for the demonstration.
STATES = {
    "project": {"active", "blocked", "completed"},
    "decision": {"accepted", "superseded"},
    "knowledge": {"draft", "published"},
}
CERTIFICATIONS = {"observed", "stated", "high", "medium", "low", "speculation"}


@dataclass(frozen=True)
class Record:
    key: str
    kind: str
    status: str
    certification: str
    source: str


@dataclass(frozen=True)
class Relation:
    source: str
    kind: Literal["depends_on", "decided_by", "supersedes"]
    target: str


class Knowledge:
    """A small typed snapshot, not a store, retriever or security boundary."""

    def __init__(self, records: tuple[Record, ...], relations: tuple[Relation, ...] = ()):
        self.records = {}
        for record in records:
            if not record.key.strip() or record.key in self.records:
                raise ValueError("missing or duplicate key")
            if record.status not in STATES.get(record.kind, set()):
                raise ValueError("invalid class or status")
            if record.certification not in CERTIFICATIONS or not record.source.strip():
                raise ValueError("certification and provenance required")
            self.records[record.key] = record
        self.relations = tuple(relations)
        for relation in relations:
            if relation.source not in self.records or relation.target not in self.records:
                raise ValueError("unresolved relation")
            if relation.source == relation.target:
                raise ValueError("self relation")
            pair = (self.records[relation.source].kind, self.records[relation.target].kind)
            allowed = {
                "depends_on": {("project", "project")},
                "decided_by": {("project", "decision")},
                "supersedes": {("decision", "decision")},
            }
            if pair not in allowed.get(relation.kind, set()):
                raise ValueError("invalid typed relation")

    def active_projects(self) -> dict[str, int]:
        """Separate catalogued assertions from directly observed records."""
        active = [r for r in self.records.values()
                  if r.kind == "project" and r.status == "active"]
        measured = sum(r.certification == "observed" for r in active)
        return {"catalogued": len(active), "observed": measured,
                "other_certification": len(active) - measured}

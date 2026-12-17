"""Reproducible knowledge and customer-health example; no external systems."""
from dataclasses import asdict
import json

from demo.intelligence import Knowledge, Record, Relation, health


def main():
    samples = {
        "unmeasured": {},
        "satisfaction_only": {"satisfaction": 100},
        "two_pillars": {"engagement": 90, "impact": 69},
        "measured_zero": dict(engagement=0, satisfaction=0, impact=0),
    }
    graph = Knowledge(
        (Record("p1", "project", "active", "observed", "synthetic checklist"),
         Record("p2", "project", "active", "stated", "synthetic report"),
         Record("d1", "decision", "accepted", "observed", "synthetic review")),
        (Relation("p1", "decided_by", "d1"),),
    )
    print(json.dumps({
        "health": {name: asdict(health(data)) for name, data in samples.items()},
        "active_projects": graph.active_projects(),
    }, default=str, indent=2))


if __name__ == "__main__":
    main()

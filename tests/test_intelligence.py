from decimal import Decimal
import unittest

from demo.intelligence import Knowledge, Record, Relation, health


class HealthTests(unittest.TestCase):
    def test_missing_is_not_zero(self):
        self.assertIsNone(health({}).score)
        self.assertEqual(health({}).status, "no_data")
        self.assertEqual(health({}).coverage, 0)
        zero = health(dict(engagement=0, satisfaction=0, impact=0))
        self.assertEqual((zero.score, zero.coverage, zero.status), (0, 100, "critical"))

    def test_one_perfect_pillar_is_partial(self):
        for name, weight in [("engagement", 40), ("satisfaction", 30), ("impact", 30)]:
            with self.subTest(name=name):
                r = health({name: 100})
                self.assertEqual((r.score, r.coverage, r.status), (100, weight, "partial"))

    def test_two_pillars_reweight(self):
        r = health({"engagement": 90, "impact": 69})
        self.assertEqual((r.score, r.coverage, r.status), (81, 70, "healthy"))
        self.assertEqual(r.missing, ("satisfaction",))

    def test_two_thirty_percent_pillars_are_sufficient(self):
        r = health({"satisfaction": 40, "impact": 80})
        self.assertEqual((r.score, r.coverage, r.status), (60, 60, "attention"))

    def test_null_and_absent_are_equivalent(self):
        self.assertEqual(health({"engagement": None}), health({}))

    def test_thresholds(self):
        for v, status in [(80, "healthy"), (79, "attention"), (60, "attention"),
                          (59, "risk"), (40, "risk"), (39, "critical")]:
            with self.subTest(value=v):
                self.assertEqual(health({p: v for p in ("engagement", "satisfaction", "impact")}).status,
                                 status)

    def test_rounding_does_not_change_underlying_classification(self):
        r = health(dict(engagement=79.999, satisfaction=79.999, impact=79.999))
        self.assertEqual(r.score, Decimal("80.00"))
        self.assertEqual(r.status, "attention")

    def test_invalid_values_rejected(self):
        for v in [-1, 101, float("nan"), float("inf"), True, "90"]:
            with self.subTest(value=v), self.assertRaises(ValueError):
                health({"engagement": v})

    def test_unknown_pillar_rejected(self):
        with self.assertRaises(ValueError):
            health({"vanity_metric": 100})


class KnowledgeTests(unittest.TestCase):
    def setUp(self):
        self.project = Record("p1", "project", "active", "observed", "synthetic audit")
        self.decision = Record("d1", "decision", "accepted", "observed", "synthetic review")

    def test_observation_distinct_from_assertion(self):
        graph = Knowledge((self.project, self.decision,
                           Record("p2", "project", "active", "stated", "synthetic claim"),
                           Record("p3", "project", "completed", "observed", "synthetic note")))
        self.assertEqual(graph.active_projects(), {
            "catalogued": 2, "observed": 1, "other_certification": 1})

    def test_status_valid_for_class(self):
        with self.assertRaises(ValueError):
            Knowledge((Record("p", "project", "accepted", "observed", "synthetic"),))

    def test_provenance_required(self):
        for certification, source in [("observed", ""), ("certain", "synthetic")]:
            with self.subTest(certification=certification), self.assertRaises(ValueError):
                Knowledge((Record("p", "project", "active", certification, source),))

    def test_duplicate_identity_rejected(self):
        with self.assertRaises(ValueError):
            Knowledge((self.project, self.project))

    def test_valid_relation(self):
        graph = Knowledge((self.project, self.decision), (Relation("p1", "decided_by", "d1"),))
        self.assertEqual(len(graph.relations), 1)

    def test_dangling_relation_rejected(self):
        with self.assertRaises(ValueError):
            Knowledge((self.project,), (Relation("p1", "decided_by", "missing"),))

    def test_wrong_type_relation_rejected(self):
        with self.assertRaises(ValueError):
            Knowledge((self.project, self.decision), (Relation("d1", "decided_by", "p1"),))

    def test_self_relation_rejected(self):
        with self.assertRaises(ValueError):
            Knowledge((self.project,), (Relation("p1", "depends_on", "p1"),))


if __name__ == "__main__":
    unittest.main()

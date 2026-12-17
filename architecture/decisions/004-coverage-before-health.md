# ADR-004 — Report measurement coverage before classifying health

**Status:** Portfolio reconstruction of inspected schema and runtime behavior.

**Context:** A customer score can be biased downward by absent data or biased upward by a favorable single measurement. A missing measurement is not evidence of zero performance.

**Decision:** Reweight over available pillars, preserve nulls, expose weighted measurement coverage, and give insufficient coverage precedence over performance classification. Report upstream measurement eligibility and missing evidence separately from the score.

**Trade-off:** Partial scores must not be compared as if they were complete observations; equal scores can represent different pillar sets. Coverage is not statistical confidence.

**Consequences:** Leadership can distinguish measurement work from business intervention. Historical reconstruction and changes to formula, eligibility and coverage rules must be versioned; no causal improvement in customer retention is inferred.

See [Case 08](../../cases/08-customer-lifecycle-intelligence.md).

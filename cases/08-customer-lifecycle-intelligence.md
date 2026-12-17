# Case 08 — Customer lifecycle intelligence: score with evidence

**Challenge:** How can leadership recognize customer risk without mistaking missing telemetry for poor performance, or a single favorable signal for a healthy account?

## The methodology and its evolution

The historical TEIA method separates its seven business phases from a three-pillar customer Health Score: engagement (40%), satisfaction (30%) and impact (30%). The current source reviewed retains these reference weights but has changed the way incomplete evidence is represented.

A versioned database migration reweights the score over measured pillars rather than converting missing values to zero. A later migration publishes coverage and distinguishes a partial measurement from a health classification. Another change keeps engagement unmeasured when no relevant consumption, impact KPI or published usage exists. This is a concrete evolution in measurement quality, not a claim of increased retention.

Let the set of measured pillars be P, with pillar score s and reference weight w:

- **Score:** sum(w × s) / sum(w), over P; no score when P is empty.
- **Coverage:** sum(w), expressed as a percentage of all pillar weights.
- **Status:** no data if no pillar is measured; partial if coverage is below 50%; otherwise healthy (80+), attention (60+), risk (40+), critical (below 40).

These values describe inspected database definitions, not a verified configuration of a live deployment. Coverage is an evidence-completeness indicator, not a probability of correctness.

| Synthetic evidence | Score | Coverage | Status |
|---|---:|---:|---|
| Nothing measured | — | 0% | No data |
| Only satisfaction = 100 | 100 | 30% | Partial |
| Engagement = 90, impact = 69 | 81 | 70% | Healthy |
| All three = 0 | 0 | 100% | Critical |

## From signals to operational action

```mermaid
flowchart LR
  I["Operational signals"] --> Q["Eligible measurements"]
  Q --> P["Three pillars"]
  P --> S["Weighted score and coverage"]
  S --> D["Torre read model"]
  D --> J["Jhon deterministic exception rules"]
  J --> H["Human review"]
  Q -.-> M["Missing or stale evidence"]
  M --> D
```

The SQL implementation contains eligibility rules for impact measurements (including sample size, snapshot versus flow accumulation and metric direction), quality guards and historical reconstruction. The read model carries pillar values, coverage and supporting evidence. The UI displays missing pillars rather than filling them with invented values.

The Jhon runtime has a canonical Torre read path and deterministic exception checks for read failure, incomplete coverage and deterioration against historical snapshots. Source tests exercise partial and missing scores as well as read errors. The recorded default-branch Python test suite passed; the dedicated database confidence tests were inspected but were not independently executed for this portfolio. The source does not prove current health of any specific account.

**What this demonstrates:** product analytics, business metric modeling, telemetry quality, uncertainty representation, source-of-truth design and accountable operational alerts.

**Try it:** a [standalone reference model](../demo/README.md) calculates the illustrative cases and tests missingness, coverage and threshold boundaries. It does not reproduce upstream KPI ingestion, satisfaction proxies, sample eligibility, historical snapshots or live alert delivery.

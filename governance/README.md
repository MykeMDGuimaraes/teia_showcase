# Governance and publication boundary

## Operational principles

1. Specify the business effect and final consumer before implementation.
2. Separate observation, decision, authorization, execution and evidence.
3. Deny when identity or permissions are ambiguous.
4. Validate external input independently of the model.
5. Reconcile uncertain effects before considering retries.
6. Require human review for material changes and releases.

## Evidence levels

- **Code present:** inspectable implementation or verified contract, not a deployment.
- **Tests passed:** a specific suite passed on a specific source snapshot.
- **Execution documented:** a historical operation is documented; no current live health check implied.
- **Measured effect:** outcome validated with baseline, denominator, time window and consumer. No measured business effect is claimed here.

## Showcase safety

The standalone demo has no external network, no real recipients, no customer data, no API keys, and no production configuration. The ledger is tamper-evident only within the model's stated assumptions; it is not a certified compliance product or production security mechanism.

Before changing this repository's visibility, review authorship, rights, every document and asset, and any newly added examples. Avoid including private repository URLs, deployment identifiers, customer names or records, screenshots of operational dashboards, raw logs or proprietary prompts. No software reuse license is declared here; the project owner must explicitly decide licensing.

## v2 review before publication

- Confirm that the ontology class and metric counts, reference Health Score rules and architecture descriptions are approved for external disclosure.
- Review the case narratives and contribution statement for individual attribution and third-party rights.
- Keep the historical knowledge graph, private implementation paths, raw database examples and client-specific workflows outside public history.
- Do not describe the observed glossary synchronization gap as fixed without a new checked artifact. Confirm any production or business-outcome claim against independent evidence before adding it.

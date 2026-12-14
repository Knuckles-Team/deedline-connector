# CONN-DEEDLINE-CONNECTOR — Research

Governing spec: [spec.md](spec.md). Plan: [plan.md](plan.md).

## Grounding

- Entry point: `deedline_connector/__init__.py:24` declares the SDK `Connector` over the brief's clients, one prefix per upstream.
- Caller: each served tool calls `deedline_connector/api_client.py:51` (the brief's operations).
- Guard: `deedline_connector/api_client.py:45` refuses an empty id before any request.
- Client: `deedline_connector/auth.py:19` builds the SDK-governed HTTP client of each upstream.
- Contract: `deedline_connector/connector_contracts.py:9` re-exports the served tuples; the declarations live one module per resource in `deedline_connector/contracts/`, each step declaring the refusals its call can produce.
- Source declaration: `deedline_connector/connector_sources.py:7` holds the declared sources.
- Ontology: `deedline_connector/ontology/deedline.ttl:10` declares the record classes with their catalog parents and the join properties.
- Tests: `tests/test_api_client.py:191` binds row `CONN-DEEDLINE-CONNECTOR-R001`.
- Existing rows: `CONN-DEEDLINE-CONNECTOR-R001`, `CONN-DEEDLINE-CONNECTOR-R002`, `CONN-DEEDLINE-CONNECTOR-R003` in [requirements.md](requirements.md).
- Test of the guard: `tests/test_api_client.py:286` binds row `CONN-DEEDLINE-CONNECTOR-R002`.
- Refusals: `tests/test_api_client.py:242` binds row `CONN-DEEDLINE-CONNECTOR-R002` over every contract step.
- Join test: `tests/test_ontology.py:31` binds row `CONN-DEEDLINE-CONNECTOR-R003`.
- Cross-repo row: `SCION-CONNECTOR-CONTROL-R019.1` (the SDK components the connector builds on).

## Assumptions

- A-1: The upstreams, their auth and their operations come from the connector brief. Status: decided D-1. Decision: the SDK client factory owns transport, authentication and TLS of each upstream.
- A-2: The operations are the brief's real ones. Status: decided D-2. Decision: extend the operations and the rows in the same change.
- A-3: An empty id is the one input the connector guards. Status: resolved-by-fact `deedline_connector/api_client.py:45`. Decision: guard that one input and let the provider refuse the rest.

## Gap sweep

- crud: `CONN-DEEDLINE-CONNECTOR-R001`
- consumers: `CONN-DEEDLINE-CONNECTOR-R001`
- config: n/a: each upstream owns its base-URL and credential variables through the SDK client factory
- docs: n/a: README and packaged skills describe the tools; no row owns prose
- observability: n/a: the SDK serve path owns trace events and metrics for every tool
- security-privacy: `CONN-DEEDLINE-CONNECTOR-R002`
- performance: n/a: one provider request per call, bounded by the SDK client
- deploy: n/a: the SDK and pipelines own images and rendering
- non-goals: `CONN-DEEDLINE-CONNECTOR-R001`

## Contradictions

- same-repo: none found against the rows of this repository
- cross-repo-index: none found with `pipelines-hook spec-id-index`; re-run it once the index is available
- constitution: none found
- ecosystem-boundaries: none found; the connector owns calls and mappings only

## Decisions

- D-1: The brief names the upstreams and their auth; the SDK client factory owns the wire.
- D-2: The generated operations are the brief's; the connector author extends the rows in the same change.
- D-3: The fleet joins are stated in the spec and the join properties are declared in the ontology.

## Alternatives

- One generic tool with an action argument. Rejected: each operation is its own tool so risk classes and approvals attach to one operation.
- A hand-written HTTP client. Rejected: the SDK client factory owns authentication, TLS, retries and rotation.
- Declare the join classes in another connector's pack. Rejected: the fleet joins classes through the catalog parents and the join properties this pack declares.

## Review

- Author: the scaffold, from the sample operations; the authoring agent replaces this line with its own name
- Reviewer: pending. A different agent must run `spec-red-team`, replace this line with its own name and close every finding it records; the scaffold never claims a review happened

## Row R005 left open (zoning and land-use sources)

- Verified surfaces: two public city map services serve zoning polygons with a district code and a designation (attributes `ZONE` and `ZONE_DESC` on one, `ZoneDes` and `ZoneClass` on the other). Neither publishes a permitted-uses field or a parcel number on the layer.
- Builder gap: a typed source reads its id from the raw record by a flat key (`item.get(id_field)` in the SDK record extractor), and a map-service record keeps its id at `attributes.OBJECTID`. The brief's `id_field` pattern refuses a dotted path, so a zoning source cannot declare a usable identifier and a sync would refuse every record with `malformed_result`.
- Coverage gap: permitted uses are not an open-data field on the surveyed layers; they live in the municipal code text.
- Until both close, `feature_query` carries zoning reads and the row stays open.

## Source coverage of R004 and R006

- Parcels with owner, assessed value and coordinates: one large city's land-use dataset. County parcel numbers, assessed values by year and sales: one large county assessor. Building permits with number, type, status, issue date and address: one large city. There is no national parcel, permit or sales API; each further jurisdiction is one more upstream block in `connector/brief.yml`.
- The county parcel universe carries no owner field; the owner is mapped only where a dataset publishes it.

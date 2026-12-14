# CONN-DEEDLINE-CONNECTOR — Deedline connector

Owner: deedline-connector.

## Outcome

The Deedline connector serves one MCP tool per brief operation and states the fleet joins.

## Scope

In scope: the operations, source mappings, prompts, skills, ontology and fleet joins of Deedline.
Out of scope: server start, tests of SDK behavior, version files, container files and gates (the SDK and pipelines own them).

## Why a new spec

No spec in this repository owns the Deedline operations.

## User Scenarios & Testing

### User Story 1 - Call a tool (Priority: P1)

An operator calls a served Deedline tool.

**Acceptance Scenarios**:

1. **Given** a valid call, **When** the tool runs, **Then** the tool sends its one request through the sdk client and returns the decoded body.

### User Story 2 - Every refusal is declared and produced (Priority: P1)

A caller makes the call the row refuses: when a caller invokes a tool and the call fails: an empty id, a refused argument, a refused credential, a rate limit, a timeout or an unreachable upstream.

**Acceptance Scenarios**:

1. **Given** that call, **When** the tool runs, **Then** The call refuses with the typed code the contracts declare, never as a swallowed result or a raw exception.

### Edge Cases

- An empty id refuses before any request is sent.
- A provider error reaches the caller as the SDK error, never as a swallowed result.

## Assumptions

- The Deedline upstreams stay reachable at the configured base URLs.
- The SDK keeps owning transport, authentication, TLS and retries.
- The operations are the brief's real ones; extending them extends the rows in the same change.

## Cross-connector use cases

The Deedline record classes join with the classes other fleet connectors serve
through the identities below. Each competency question joins this connector's classes
with the classes served by at least two other fleet connectors.

### CQ-1 Which deedline parcels carry the flood hazard zones and storm surge exposure that breakwater maps for the same land plan?

- Join keys: parcel geometry to NFHL FIRM panel and zone codes; county ids to gauge geography
- OWL: SocrataDataset parcelRecords core:Dataset; ArcgisFeature parcelGeometry core:Feature
- SHACL: every parcel record names its jurisdiction and geometry source
- UQL: SELECT ?p ?d WHERE { ?p a de:SocrataDataset ; de:parcelRecords ?d }

The join properties the ontology declares for this question:

- `:parcelRecords` joins `:SocrataDataset` onto the declared core class `core:Dataset`.
- `:parcelGeometry` joins `:ArcgisFeature` onto the declared core class `core:Feature`.

### CQ-2 Which deedline permits and appraisal values correspond to the communities, schools and broadband gaps that townsquare catalogs around the same parcels?

- Join keys: permit addresses and parcel ids to community geographies and census blocks
- OWL: SocrataDataset permitRecords core:Dataset; SocrataDataset appraisalRoll core:Dataset
- SHACL: every permit record names the parcel or address it applies to
- UQL: SELECT ?p ?a WHERE { ?p a de:SocrataDataset ; de:permitRecords ?a }

The join properties the ontology declares for this question:

- `:permitRecords` joins `:SocrataDataset` onto the declared core class `core:Dataset`.
- `:appraisalRoll` joins `:SocrataDataset` onto the declared core class `core:Dataset`.

### CQ-3 Which deedline parcels and zoning districts carry the protected species ranges and wetlands that fieldguide and stratigraph map on the same ground?

- Join keys: parcel geography to taxon range polygons and wetland polygons
- OWL: ArcgisFeature zoningDistrict core:Region; ArcgisFeature salesComparable core:Document
- SHACL: every zoning district feature names the jurisdiction it belongs to
- UQL: SELECT ?z ?r WHERE { ?z a de:ArcgisFeature ; de:zoningDistrict ?r }

The join properties the ontology declares for this question:

- `:zoningDistrict` joins `:ArcgisFeature` onto the declared core class `core:Region`.
- `:salesComparable` joins `:ArcgisFeature` onto the declared core class `core:Document`.

### CQ-4 Which deedline parcels resolve to the place identities that concordance catalogs under the same names?

- Join keys: county, municipality and census tract names and FIPS codes to QIDs
- OWL: SocrataDataset jurisdictionIdentity core:GeopoliticalEntity; SocrataCatalogHit catalogHitIdentity core:GeopoliticalEntity
- SHACL: every land record dataset names its jurisdiction identity
- UQL: SELECT ?s ?g WHERE { ?s a de:SocrataDataset ; de:jurisdictionIdentity ?g }

The join properties the ontology declares for this question:

- `:jurisdictionIdentity` joins `:SocrataDataset` onto the declared core class `core:GeopoliticalEntity`.
- `:catalogHitIdentity` joins `:SocrataCatalogHit` onto the declared core class `core:GeopoliticalEntity`.

### CQ-5 Which deedline parcel records fall in the counties and municipalities that concordance names?

- Join keys: parcel number and jurisdiction to county and municipality identities
- OWL: ParcelRecord parcelJurisdiction core:GeopoliticalEntity
- SHACL: every parcel record names its jurisdiction
- UQL: SELECT ?p ?g WHERE { ?p a de:ParcelRecord ; de:parcelJurisdiction ?g }

The join properties the ontology declares for this question:

- `:parcelJurisdiction` joins `:ParcelRecord` onto the declared core class `core:GeopoliticalEntity`.

### CQ-6 Which deedline building permits fall in the communities that townsquare catalogs?

- Join keys: permit street address to community geography
- OWL: BuildingPermit permitCommunity core:Region
- SHACL: every permit record names the parcel or address it applies to
- UQL: SELECT ?p ?r WHERE { ?p a de:BuildingPermit ; de:permitCommunity ?r }

The join properties the ontology declares for this question:

- `:permitCommunity` joins `:BuildingPermit` onto the declared core class `core:Region`.

### CQ-7 Which deedline sales comparables sit on parcels that breakwater maps for flood hazard?

- Join keys: sale parcel number to parcel geometry and flood zone
- OWL: SaleComparable comparableParcel core:Feature
- SHACL: every sales comparable names its parcel number
- UQL: SELECT ?s ?f WHERE { ?s a de:SaleComparable ; de:comparableParcel ?f }

The join properties the ontology declares for this question:

- `:comparableParcel` joins `:SaleComparable` onto the declared core class `core:Feature`.

### CQ-8 Which deedline zoning districts cover the ground where fieldguide and stratigraph map habitat?

- Join keys: zoning district geography to taxon range and wetland polygons
- OWL: ZoningDistrict districtRegion core:Region
- SHACL: every zoning district names the jurisdiction it belongs to
- UQL: SELECT ?z ?r WHERE { ?z a de:ZoningDistrict ; de:districtRegion ?r }

The join properties the ontology declares for this question:

- `:districtRegion` joins `:ZoningDistrict` onto the declared core class `core:Region`.

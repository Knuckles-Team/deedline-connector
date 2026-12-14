# deedline-connector

![PyPI - Version](https://img.shields.io/pypi/v/deedline-connector)
![PyPI - License](https://img.shields.io/pypi/l/deedline-connector)
![GitHub last commit](https://img.shields.io/github/last-commit/Knuckles-Team/deedline-connector)

> MCP connector for Deedline.

## Overview

The connector serves the Deedline API over MCP, one tool per operation, one prefix per upstream. The SDK serves everything over MCP: tools, prompts, skills, ontology resources and the data-source declaration (`connector://resources`).

## Tools

The SDK serves one tool per operation, named `<prefix>_<method>`, one prefix per upstream. The HTTP verb sets the risk class: GET reads, PUT and POST write, DELETE asks for confirmation.

| Tool | What it does |
|---|---|
| `socrata_dataset_metadata` | Dataset metadata (columns, types, attribution) by four-by-four id |
| `socrata_dataset_rows` | Dataset rows with legacy pagination |
| `socrata_soda3_query` | SODA 3.0 SQL-style query over a dataset |
| `socrata_catalog_catalog_search` | Search the national Socrata open-data catalog for datasets |
| `arcgis_service_info` | MapServer service description and layer list |
| `arcgis_feature_query` | Query features of one MapServer layer (attribute, spatial and count) |
| `arcgis_search_item_search` | Search ArcGIS items (datasets, services, maps) by keyword |
| `parcels_nyc_list_lots` | Tax lots of the municipal land-use dataset (borough, block, lot, owner, assessed value, coordinates) |
| `parcels_cook_list_parcels` | Parcel universe of the county assessor (parcel number, township, coordinates) |
| `parcels_cook_list_assessed_values` | Assessed values by parcel number and year from the county assessor |
| `parcels_cook_list_sales` | Parcel sales of the county assessor (parcel number, sale date and price) |
| `permits_chicago_list_permits` | Building permits of the city (permit number, type, status, issue date, street address) |
| `zoning_portland_list_zones` | Zoning designation polygons of the city, attributes only |
| `zoning_charlotte_list_zones` | Zoning district polygons of the city, attributes only |

## Data sources

Declared in `deedline_connector/connector_sources.py` and served as `connector://resources`.

| Source | Tool | Record type |
|---|---|---|
| `socrata_socrata_dataset` | `socrata_dataset_metadata` | `SocrataDataset` |
| `socrata_catalog_socrata_catalog_hit` | `socrata_catalog_catalog_search` | `SocrataCatalogHit` |
| `arcgis_arcgis_feature` | `arcgis_service_info` | `ArcgisFeature` |
| `arcgis_search_arcgis_feature` | `arcgis_search_item_search` | `ArcgisFeature` |
| `parcels_nyc_parcel_record` | `parcels_nyc_list_lots` | `ParcelRecord` |
| `parcels_cook_parcel_record_universe` | `parcels_cook_list_parcels` | `ParcelRecord` |
| `parcels_cook_parcel_record_assessed` | `parcels_cook_list_assessed_values` | `ParcelRecord` |
| `parcels_cook_sale_comparable` | `parcels_cook_list_sales` | `SaleComparable` |
| `permits_chicago_building_permit` | `permits_chicago_list_permits` | `BuildingPermit` |
| `zoning_portland_zoning_district` | `zoning_portland_list_zones` | `ZoningDistrict` |
| `zoning_charlotte_zoning_district` | `zoning_charlotte_list_zones` | `ZoningDistrict` |

## Installation

```bash
pip install deedline-connector
deedline-connector --transport stdio
```

For HTTP, `deedline-connector --transport streamable-http --host 0.0.0.0 --port 8000`. The connector is also published as a container image by the shared release pipeline.

## Configuration

| Variable | Kind | Meaning |
|---|---|---|
| `DEEDLINE_SOCRATA_BASE_URL` | Endpoint | The socrata API base URL. |
| `DEEDLINE_SOCRATA_CATALOG_BASE_URL` | Endpoint | The socrata_catalog API base URL. |
| `DEEDLINE_ARCGIS_BASE_URL` | Endpoint | The arcgis API base URL. |
| `DEEDLINE_ARCGIS_SEARCH_BASE_URL` | Endpoint | The arcgis_search API base URL. |
| `DEEDLINE_NYC_BASE_URL` | Endpoint | The parcels_nyc API base URL. |
| `DEEDLINE_COOK_BASE_URL` | Endpoint | The parcels_cook API base URL. |
| `DEEDLINE_PARCELS_COOK_UNIVERSE_BASE_URL` | Endpoint | The base URL of the `parcels_cook_parcel_record_universe` instance. |
| `DEEDLINE_PARCELS_COOK_ASSESSED_BASE_URL` | Endpoint | The base URL of the `parcels_cook_parcel_record_assessed` instance. |
| `DEEDLINE_CHICAGO_BASE_URL` | Endpoint | The permits_chicago API base URL. |
| `DEEDLINE_PORTLAND_BASE_URL` | Endpoint | The zoning_portland API base URL. |
| `DEEDLINE_CHARLOTTE_BASE_URL` | Endpoint | The zoning_charlotte API base URL. |

Transport, auth, TLS profile, retries and credential rotation are SDK components; see the scion-sdk documentation for the inherited `SCION_*` and `MCP_*` variables.

## Specifications

Every behavior is a row in `specs/deedline-connector/` with a bound test (`specs/README.md` indexes the specs). Status is computed, never written. `specs/deedline-connector/research.md` ends with a `Reviewer:` line that reads `pending` until a different agent has run the `spec-red-team` skill.

## Development

```bash
uv sync --all-extras
uv run pytest
uvx pre-commit run --all-files
```

`AGENTS.md` holds the contributor guidance, the spec-driven flow and the release steps (bump first, tag last).

## License

MIT. See `LICENSE`.

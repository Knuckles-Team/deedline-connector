---
name: deedline-operations
skill_type: skill
domain: connector
description: Operate Deedline through its MCP tools. Use when reading or changing Deedline records.
---

# Deedline operations

Read before you change. Ask for approval before any write; delete only after the user confirms.

## Socrata
- `socrata_dataset_metadata`: read. Dataset metadata (columns, types, attribution) by four-by-four id.
- `socrata_dataset_rows`: read. Dataset rows with legacy pagination.
- `socrata_soda3_query`: read. SODA 3.0 SQL-style query over a dataset.

## Socrata Catalog
- `socrata_catalog_catalog_search`: read. Search the national Socrata open-data catalog for datasets.

## Arcgis
- `arcgis_service_info`: read. MapServer service description and layer list.
- `arcgis_feature_query`: read. Query features of one MapServer layer (attribute, spatial and count).

## Arcgis Search
- `arcgis_search_item_search`: read. Search ArcGIS items (datasets, services, maps) by keyword.

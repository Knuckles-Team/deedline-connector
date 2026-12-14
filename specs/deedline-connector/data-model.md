# CONN-DEEDLINE-CONNECTOR — Data model

The records below are the types this connector adds. The row that defines each type is `CONN-DEEDLINE-CONNECTOR-R001`; the classes and join properties are declared in the ontology block of `deedline_connector/ontology/deedline.ttl`.

## Record classes

- `SocrataDataset` (Socrata Dataset) rolls up onto `core:Dataset`, `core:Concept`.
  - Source `socrata_socrata_dataset` read by `socrata_dataset_metadata`; the id is `id`; fields: `id` from `id`.
- `SocrataCatalogHit` (Socrata Catalog Hit) rolls up onto `core:SearchHit`, `core:Concept`.
  - Source `socrata_catalog_socrata_catalog_hit` read by `socrata_catalog_catalog_search`; the id is `id`; fields: `id` from `id`.
- `ArcgisFeature` (Arcgis Feature) rolls up onto `core:Feature`, `core:Concept`.
  - Source `arcgis_arcgis_feature` read by `arcgis_service_info`; the id is `id`; fields: `id` from `id`.
  - Source `arcgis_search_arcgis_feature` read by `arcgis_search_item_search`; the id is `id`; fields: `id` from `id`.

## Ontology

Join properties the ontology declares:

- `parcelRecords` joins `SocrataDataset` onto the core class `Dataset`.
- `parcelGeometry` joins `ArcgisFeature` onto the core class `Feature`.
- `permitRecords` joins `SocrataDataset` onto the core class `Dataset`.
- `appraisalRoll` joins `SocrataDataset` onto the core class `Dataset`.
- `zoningDistrict` joins `ArcgisFeature` onto the core class `Region`.
- `salesComparable` joins `ArcgisFeature` onto the core class `Document`.
- `jurisdictionIdentity` joins `SocrataDataset` onto the core class `GeopoliticalEntity`.
- `catalogHitIdentity` joins `SocrataCatalogHit` onto the core class `GeopoliticalEntity`.

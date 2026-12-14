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
- `ParcelRecord` (Parcel Record) rolls up onto `core:Feature`, `core:Concept`.
  - Source `parcels_nyc_parcel_record` read by `parcels_nyc_list_lots`; the id is `bbl`; fields: `parcel_number` from `bbl`, `owner` from `ownername`, `appraised_value` from `assesstot`, `latitude` from `latitude`, `longitude` from `longitude`, `address` from `address`, `zoning_district` from `zonedist1`.
  - Source `parcels_cook_parcel_record_universe` read by `parcels_cook_list_parcels`; the id is `pin`; fields: `parcel_number` from `pin`, `year` from `year`, `township` from `township_name`, `latitude` from `lat`, `longitude` from `lon`.
  - Source `parcels_cook_parcel_record_assessed` read by `parcels_cook_list_assessed_values`; the id is `row_id`; fields: `row_id` from `row_id`, `parcel_number` from `pin`, `year` from `year`, `appraised_value` from `board_tot`.
- `BuildingPermit` (Building Permit) rolls up onto `core:Document`, `core:Concept`.
  - Source `permits_chicago_building_permit` read by `permits_chicago_list_permits`; the id is `permit_`; fields: `permit_number` from `permit_`, `permit_type` from `permit_type`, `status` from `permit_status`, `issue_date` from `issue_date`, `street_number` from `street_number`, `street_name` from `street_name`.
- `ZoningDistrict` (Zoning District) rolls up onto `core:Region`, `core:Concept`.
  - Source `zoning_portland_zoning_district` read by `zoning_portland_list_zones`; the id is `attributes.OBJECTID`; fields: `object_id` from `attributes.OBJECTID`, `district_code` from `attributes.ZONE`, `designation` from `attributes.ZONE_DESC`, `plan_designation` from `attributes.CMP_DESC`.
  - Source `zoning_charlotte_zoning_district` read by `zoning_charlotte_list_zones`; the id is `attributes.OBJECTID`; fields: `object_id` from `attributes.OBJECTID`, `district_code` from `attributes.ZoneDes`, `designation` from `attributes.ZoneClass`, `overlay` from `attributes.Overlay`.
- `SaleComparable` (Sale Comparable) rolls up onto `core:Document`, `core:Concept`.
  - Source `parcels_cook_sale_comparable` read by `parcels_cook_list_sales`; the id is `row_id`; fields: `row_id` from `row_id`, `parcel_number` from `pin`, `sale_date` from `sale_date`, `sale_price` from `sale_price`, `deed_type` from `deed_type`.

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
- `parcelJurisdiction` joins `ParcelRecord` onto the core class `GeopoliticalEntity`.
- `permitCommunity` joins `BuildingPermit` onto the core class `Region`.
- `comparableParcel` joins `SaleComparable` onto the core class `Feature`.
- `districtRegion` joins `ZoningDistrict` onto the core class `Region`.

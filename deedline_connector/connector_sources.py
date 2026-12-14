"""Declared data sources: typed data the SDK reads with `load_declaration`."""

from scion_sdk.ingest.live_declaration import source_meta

SCHEMA_VERSION = 1

SOURCES = (
    source_meta(
        tool="socrata_dataset_metadata",
        source_id="socrata_socrata_dataset",
        record_type="SocrataDataset",
        id_field="id",
        ontology_class="SocrataDataset",
        fields={"id": "id"},
    ),
    source_meta(
        tool="socrata_catalog_catalog_search",
        source_id="socrata_catalog_socrata_catalog_hit",
        record_type="SocrataCatalogHit",
        id_field="id",
        ontology_class="SocrataCatalogHit",
        fields={"id": "id"},
    ),
    source_meta(
        tool="arcgis_service_info",
        source_id="arcgis_arcgis_feature",
        record_type="ArcgisFeature",
        id_field="id",
        ontology_class="ArcgisFeature",
        fields={"id": "id"},
    ),
    source_meta(
        tool="arcgis_search_item_search",
        source_id="arcgis_search_arcgis_feature",
        record_type="ArcgisFeature",
        id_field="id",
        ontology_class="ArcgisFeature",
        fields={"id": "id"},
    ),
    source_meta(
        tool="parcels_nyc_list_lots",
        source_id="parcels_nyc_parcel_record",
        record_type="ParcelRecord",
        id_field="bbl",
        ontology_class="ParcelRecord",
        fields={
            "bbl": "bbl",
            "ownername": "ownername",
            "assesstot": "assesstot",
            "latitude": "latitude",
            "longitude": "longitude",
            "address": "address",
            "zonedist1": "zonedist1",
        },
    ),
    source_meta(
        tool="parcels_cook_list_parcels",
        source_id="parcels_cook_parcel_record_universe",
        record_type="ParcelRecord",
        id_field="pin",
        ontology_class="ParcelRecord",
        fields={
            "pin": "pin",
            "year": "year",
            "township_name": "township_name",
            "lat": "lat",
            "lon": "lon",
        },
    ),
    source_meta(
        tool="parcels_cook_list_assessed_values",
        source_id="parcels_cook_parcel_record_assessed",
        record_type="ParcelRecord",
        id_field="row_id",
        ontology_class="ParcelRecord",
        fields={
            "row_id": "row_id",
            "pin": "pin",
            "year": "year",
            "board_tot": "board_tot",
        },
    ),
    source_meta(
        tool="parcels_cook_list_sales",
        source_id="parcels_cook_sale_comparable",
        record_type="SaleComparable",
        id_field="row_id",
        ontology_class="SaleComparable",
        fields={
            "row_id": "row_id",
            "pin": "pin",
            "sale_date": "sale_date",
            "sale_price": "sale_price",
            "deed_type": "deed_type",
        },
    ),
    source_meta(
        tool="permits_chicago_list_permits",
        source_id="permits_chicago_building_permit",
        record_type="BuildingPermit",
        id_field="permit_",
        ontology_class="BuildingPermit",
        fields={
            "permit_": "permit_",
            "permit_type": "permit_type",
            "permit_status": "permit_status",
            "issue_date": "issue_date",
            "street_number": "street_number",
            "street_name": "street_name",
        },
    ),
)

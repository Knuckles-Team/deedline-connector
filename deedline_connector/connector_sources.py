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
)

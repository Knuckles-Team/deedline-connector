"""The data locations of the surface: one per declared source."""

from scion_sdk.surface_contracts import DataLocation

LOCATIONS = (
    DataLocation(
        "socrata_socrata_dataset",
        ("SocrataDataset",),
        "DEEDLINE_SOCRATA_BASE_URL",
        "socrata_dataset_metadata",
        federation_key="id",
    ),
    DataLocation(
        "socrata_catalog_socrata_catalog_hit",
        ("SocrataCatalogHit",),
        "DEEDLINE_SOCRATA_CATALOG_BASE_URL",
        "socrata_catalog_catalog_search",
        federation_key="id",
    ),
    DataLocation(
        "arcgis_arcgis_feature",
        ("ArcgisFeature",),
        "DEEDLINE_ARCGIS_BASE_URL",
        "arcgis_service_info",
        federation_key="id",
    ),
    DataLocation(
        "arcgis_search_arcgis_feature",
        ("ArcgisFeature",),
        "DEEDLINE_ARCGIS_SEARCH_BASE_URL",
        "arcgis_search_item_search",
        federation_key="id",
    ),
)

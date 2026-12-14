"""MCP connector for Deedline."""

from scion_sdk.connector import Connector

from .api_client import (
    ArcgisApi,
    ArcgisSearchApi,
    ParcelsCookApi,
    ParcelsNycApi,
    PermitsChicagoApi,
    SocrataApi,
    SocrataCatalogApi,
    ZoningCharlotteApi,
    ZoningPortlandApi,
)
from .auth import (
    get_arcgis_client,
    get_arcgis_search_client,
    get_parcels_cook_client,
    get_parcels_nyc_client,
    get_permits_chicago_client,
    get_socrata_catalog_client,
    get_socrata_client,
    get_zoning_charlotte_client,
    get_zoning_portland_client,
)

connector = Connector(
    api=SocrataApi,
    get_client=get_socrata_client,
    tool_prefix="socrata",
    verbose_targets=(
        {
            "client_cls": SocrataCatalogApi,
            "get_client": get_socrata_catalog_client,
            "prefix": "socrata_catalog",
        },
        {"client_cls": ArcgisApi, "get_client": get_arcgis_client, "prefix": "arcgis"},
        {
            "client_cls": ArcgisSearchApi,
            "get_client": get_arcgis_search_client,
            "prefix": "arcgis_search",
        },
        {
            "client_cls": ParcelsNycApi,
            "get_client": get_parcels_nyc_client,
            "prefix": "parcels_nyc",
        },
        {
            "client_cls": ParcelsCookApi,
            "get_client": get_parcels_cook_client,
            "prefix": "parcels_cook",
        },
        {
            "client_cls": PermitsChicagoApi,
            "get_client": get_permits_chicago_client,
            "prefix": "permits_chicago",
        },
        {
            "client_cls": ZoningPortlandApi,
            "get_client": get_zoning_portland_client,
            "prefix": "zoning_portland",
        },
        {
            "client_cls": ZoningCharlotteApi,
            "get_client": get_zoning_charlotte_client,
            "prefix": "zoning_charlotte",
        },
    ),
    instructions="Operate Deedline. Read before you change; confirm before you delete.",
)

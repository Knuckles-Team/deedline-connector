"""MCP connector for Deedline."""

from scion_sdk.connector import Connector

from .api_client import ArcgisApi, ArcgisSearchApi, SocrataApi, SocrataCatalogApi
from .auth import (
    get_arcgis_client,
    get_arcgis_search_client,
    get_socrata_catalog_client,
    get_socrata_client,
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
    ),
    instructions="Operate Deedline. Read before you change; confirm before you delete.",
)

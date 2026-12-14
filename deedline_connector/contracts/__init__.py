"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .arcgis_arcgis import ARCGIS_ARCGIS_CONTRACTS, ARCGIS_ARCGIS_LINKS
from .arcgis_search_sharing import (
    ARCGIS_SEARCH_SHARING_CONTRACTS,
    ARCGIS_SEARCH_SHARING_LINKS,
)
from .socrata_api import SOCRATA_API_CONTRACTS, SOCRATA_API_LINKS
from .socrata_catalog_api import (
    SOCRATA_CATALOG_API_CONTRACTS,
    SOCRATA_CATALOG_API_LINKS,
)
from .socrata_resource import SOCRATA_RESOURCE_CONTRACTS, SOCRATA_RESOURCE_LINKS

CONTRACTS = (
    *SOCRATA_API_CONTRACTS,
    *SOCRATA_RESOURCE_CONTRACTS,
    *SOCRATA_CATALOG_API_CONTRACTS,
    *ARCGIS_ARCGIS_CONTRACTS,
    *ARCGIS_SEARCH_SHARING_CONTRACTS,
)
LINKS = (
    *SOCRATA_API_LINKS,
    *SOCRATA_RESOURCE_LINKS,
    *SOCRATA_CATALOG_API_LINKS,
    *ARCGIS_ARCGIS_LINKS,
    *ARCGIS_SEARCH_SHARING_LINKS,
)
ROLES = (
    BusinessRole(
        "steward",
        tasks=(
            "socrata-api",
            "socrata-resource",
            "socrata_catalog-api",
            "arcgis-arcgis",
            "arcgis_search-sharing",
        ),
    ),
)

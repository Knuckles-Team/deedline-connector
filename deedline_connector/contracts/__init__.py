"""The contracts package: the served tuples, assembled one resource at a time."""

from scion_sdk.surface_contracts import BusinessRole

from ._locations import LOCATIONS as LOCATIONS
from .arcgis_arcgis import ARCGIS_ARCGIS_CONTRACTS, ARCGIS_ARCGIS_LINKS
from .arcgis_search_sharing import (
    ARCGIS_SEARCH_SHARING_CONTRACTS,
    ARCGIS_SEARCH_SHARING_LINKS,
)
from .parcels_cook_resource import (
    PARCELS_COOK_RESOURCE_CONTRACTS,
    PARCELS_COOK_RESOURCE_LINKS,
)
from .parcels_nyc_resource import (
    PARCELS_NYC_RESOURCE_CONTRACTS,
    PARCELS_NYC_RESOURCE_LINKS,
)
from .permits_chicago_resource import (
    PERMITS_CHICAGO_RESOURCE_CONTRACTS,
    PERMITS_CHICAGO_RESOURCE_LINKS,
)
from .socrata_api import SOCRATA_API_CONTRACTS, SOCRATA_API_LINKS
from .socrata_catalog_api import (
    SOCRATA_CATALOG_API_CONTRACTS,
    SOCRATA_CATALOG_API_LINKS,
)
from .socrata_resource import SOCRATA_RESOURCE_CONTRACTS, SOCRATA_RESOURCE_LINKS
from .zoning_charlotte_arcgis import (
    ZONING_CHARLOTTE_ARCGIS_CONTRACTS,
    ZONING_CHARLOTTE_ARCGIS_LINKS,
)
from .zoning_portland_arcgis import (
    ZONING_PORTLAND_ARCGIS_CONTRACTS,
    ZONING_PORTLAND_ARCGIS_LINKS,
)

CONTRACTS = (
    *SOCRATA_API_CONTRACTS,
    *SOCRATA_RESOURCE_CONTRACTS,
    *SOCRATA_CATALOG_API_CONTRACTS,
    *ARCGIS_ARCGIS_CONTRACTS,
    *ARCGIS_SEARCH_SHARING_CONTRACTS,
    *PARCELS_NYC_RESOURCE_CONTRACTS,
    *PARCELS_COOK_RESOURCE_CONTRACTS,
    *PERMITS_CHICAGO_RESOURCE_CONTRACTS,
    *ZONING_PORTLAND_ARCGIS_CONTRACTS,
    *ZONING_CHARLOTTE_ARCGIS_CONTRACTS,
)
LINKS = (
    *SOCRATA_API_LINKS,
    *SOCRATA_RESOURCE_LINKS,
    *SOCRATA_CATALOG_API_LINKS,
    *ARCGIS_ARCGIS_LINKS,
    *ARCGIS_SEARCH_SHARING_LINKS,
    *PARCELS_NYC_RESOURCE_LINKS,
    *PARCELS_COOK_RESOURCE_LINKS,
    *PERMITS_CHICAGO_RESOURCE_LINKS,
    *ZONING_PORTLAND_ARCGIS_LINKS,
    *ZONING_CHARLOTTE_ARCGIS_LINKS,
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
            "parcels_nyc-resource",
            "parcels_cook-resource",
            "permits_chicago-resource",
            "zoning_portland-arcgis",
            "zoning_charlotte-arcgis",
        ),
    ),
)

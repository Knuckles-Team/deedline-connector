"""The place each Deedline upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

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

# Auth scheme, TLS profile, delegation, retries and credential rotation are SDK
# components. Swap a scheme — `Bearer`, `NoAuth`, `ApiKey`, `Basic`,
# `ClientCredentials`, `RefreshToken` or `SessionLogin` — to match the API.

_socrata_http = client_factory(
    url_env="DEEDLINE_SOCRATA_BASE_URL",
    auth=NoAuth(),
    tls="socrata",
    delegation=True,
)

_socrata_catalog_http = client_factory(
    url_env="DEEDLINE_SOCRATA_CATALOG_BASE_URL",
    auth=NoAuth(),
    tls="socrata_catalog",
    delegation=True,
)

_arcgis_http = client_factory(
    url_env="DEEDLINE_ARCGIS_BASE_URL",
    auth=NoAuth(),
    tls="arcgis",
    delegation=True,
)

_arcgis_search_http = client_factory(
    url_env="DEEDLINE_ARCGIS_SEARCH_BASE_URL",
    auth=NoAuth(),
    tls="arcgis_search",
    delegation=True,
)

_parcels_nyc_http = client_factory(
    url_env="DEEDLINE_NYC_BASE_URL",
    auth=NoAuth(),
    tls="parcels_nyc",
    delegation=True,
)

_parcels_cook_http = client_factory(
    url_env="DEEDLINE_COOK_BASE_URL",
    auth=NoAuth(),
    tls="parcels_cook",
    delegation=True,
)

_permits_chicago_http = client_factory(
    url_env="DEEDLINE_CHICAGO_BASE_URL",
    auth=NoAuth(),
    tls="permits_chicago",
    delegation=True,
)

_zoning_portland_http = client_factory(
    url_env="DEEDLINE_PORTLAND_BASE_URL",
    auth=NoAuth(),
    tls="zoning_portland",
    delegation=True,
)

_zoning_charlotte_http = client_factory(
    url_env="DEEDLINE_CHARLOTTE_BASE_URL",
    auth=NoAuth(),
    tls="zoning_charlotte",
    delegation=True,
)


def get_socrata_client() -> SocrataApi:
    """Return the socrata client over the SDK-governed HTTP client."""
    return SocrataApi(_socrata_http())


def get_socrata_catalog_client() -> SocrataCatalogApi:
    """Return the socrata_catalog client over the SDK-governed HTTP client."""
    return SocrataCatalogApi(_socrata_catalog_http())


def get_arcgis_client() -> ArcgisApi:
    """Return the arcgis client over the SDK-governed HTTP client."""
    return ArcgisApi(_arcgis_http())


def get_arcgis_search_client() -> ArcgisSearchApi:
    """Return the arcgis_search client over the SDK-governed HTTP client."""
    return ArcgisSearchApi(_arcgis_search_http())


def get_parcels_nyc_client() -> ParcelsNycApi:
    """Return the parcels_nyc client over the SDK-governed HTTP client."""
    return ParcelsNycApi(_parcels_nyc_http())


def get_parcels_cook_client() -> ParcelsCookApi:
    """Return the parcels_cook client over the SDK-governed HTTP client."""
    return ParcelsCookApi(_parcels_cook_http())


def get_permits_chicago_client() -> PermitsChicagoApi:
    """Return the permits_chicago client over the SDK-governed HTTP client."""
    return PermitsChicagoApi(_permits_chicago_http())


def get_zoning_portland_client() -> ZoningPortlandApi:
    """Return the zoning_portland client over the SDK-governed HTTP client."""
    return ZoningPortlandApi(_zoning_portland_http())


def get_zoning_charlotte_client() -> ZoningCharlotteApi:
    """Return the zoning_charlotte client over the SDK-governed HTTP client."""
    return ZoningCharlotteApi(_zoning_charlotte_http())

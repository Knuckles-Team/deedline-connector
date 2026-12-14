"""The place each Deedline upstream client is declared, from SDK components."""

from scion_sdk.auth.declare import NoAuth, client_factory

from .api_client import ArcgisApi, ArcgisSearchApi, SocrataApi, SocrataCatalogApi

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

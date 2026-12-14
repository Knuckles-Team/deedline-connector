"""The Deedline API operations, generated from the connector brief.

The SDK serves one MCP tool per public method, one prefix per upstream. The HTTP
verb in each docstring sets the tool's risk class: GET is read-only, PUT and POST
write, DELETE is destructive and asks the caller to confirm.
"""

from typing import Any

import httpx
from scion_sdk.exceptions import RefusalError


def _compact(values: dict[str, Any]) -> dict[str, Any]:
    """The arguments the caller set; an unset optional argument is not sent."""
    return {key: value for key, value in values.items() if value is not None}


def _result(response: Any) -> dict[str, Any]:
    """The decoded body, or an empty object for a reply with no body."""
    return response.json() if getattr(response, "content", b"") else {}


def _send(call: Any, *args: Any, **kwargs: Any) -> dict[str, Any]:
    """One request: transport failures and error replies become the typed refusals."""
    try:
        response = call(*args, **kwargs)
    except httpx.TimeoutException:
        raise RefusalError("TIMEOUT", "the call exceeded its bound") from None
    except httpx.RequestError:
        raise RefusalError(
            "UPSTREAM_UNAVAILABLE", "the upstream is unreachable"
        ) from None
    if response.status_code == 429:
        raise RefusalError("RATE_LIMITED", "the upstream rate limited the call")
    if response.status_code in (401, 403):
        raise RefusalError("AUTH_FAILED", "the upstream refused the credential")
    if response.status_code == 404:
        raise RefusalError("NOT_FOUND", "no record has the id")
    if response.status_code in (400, 422):
        raise RefusalError("INVALID_ARGUMENT", "the upstream refused the arguments")
    return _result(response)


def _require_id(value: Any, name: str = "id") -> None:
    """Refuse an empty path argument with the code `connector_contracts.py` declares, before any request."""
    if value is None or value == "":
        raise RefusalError("NOT_FOUND", f"the {name} is empty, so no record has it")


class SocrataApi:
    """One method per Deedline Socrata API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def dataset_metadata(self, dataset_id: str) -> dict[str, Any]:
        """GET /api/views/{dataset_id}.json: Dataset metadata (columns, types, attribution) by four-by-four id."""
        _require_id(dataset_id, "dataset_id")
        return _send(
            self._http.get,
            f"/api/views/{dataset_id}.json",
        )

    def dataset_rows(
        self, dataset_id: str, max_row: int | None = None, offset: int | None = None
    ) -> dict[str, Any]:
        """GET /api/views/{dataset_id}/rows.json: Dataset rows with legacy pagination."""
        _require_id(dataset_id, "dataset_id")
        return _send(
            self._http.get,
            f"/api/views/{dataset_id}/rows.json",
            params=_compact({"maxRow": max_row, "offset": offset}),
        )

    def soda3_query(
        self,
        dataset_id: str,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/{dataset_id}.json: SODA 3.0 SQL-style query over a dataset."""
        _require_id(dataset_id, "dataset_id")
        return _send(
            self._http.get,
            f"/resource/{dataset_id}.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class SocrataCatalogApi:
    """One method per Deedline Socrata Catalog API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def catalog_search(
        self, q: str | None = None, limit: int | None = None, cursor: str | None = None
    ) -> dict[str, Any]:
        """GET /api/catalog/v1: Search the national Socrata open-data catalog for datasets."""
        return _send(
            self._http.get,
            "/api/catalog/v1",
            params=_compact({"q": q, "limit": limit, "cursor": cursor}),
        )


class ArcgisApi:
    """One method per Deedline Arcgis API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def service_info(
        self, service_name: str, service_type: str, f: str | None = None
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/{service_name}/{service_type}/MapServer: MapServer service description and layer list."""
        _require_id(service_name, "service_name")
        _require_id(service_type, "service_type")
        return _send(
            self._http.get,
            f"/arcgis/rest/services/{service_name}/{service_type}/MapServer",
            params=_compact({"f": f}),
        )

    def feature_query(
        self,
        service_name: str,
        service_type: str,
        layer_id: str,
        where: str | None = None,
        object_ids: str | None = None,
        out_fields: str | None = None,
        out_sr: int | None = None,
        in_sr: int | None = None,
        geometry: str | None = None,
        geometry_type: str | None = None,
        spatial_rel: str | None = None,
        return_geometry: bool | None = None,
        return_count_only: bool | None = None,
        result_offset: int | None = None,
        result_record_count: int | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/{service_name}/{service_type}/MapServer/{layer_id}/query: Query features of one MapServer layer (attribute, spatial and count)."""
        _require_id(service_name, "service_name")
        _require_id(service_type, "service_type")
        _require_id(layer_id, "layer_id")
        return _send(
            self._http.get,
            f"/arcgis/rest/services/{service_name}/{service_type}/MapServer/{layer_id}/query",
            params=_compact(
                {
                    "where": where,
                    "objectIds": object_ids,
                    "outFields": out_fields,
                    "outSR": out_sr,
                    "inSR": in_sr,
                    "geometry": geometry,
                    "geometryType": geometry_type,
                    "spatialRel": spatial_rel,
                    "returnGeometry": return_geometry,
                    "returnCountOnly": return_count_only,
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                    "f": f,
                }
            ),
        )


class ArcgisSearchApi:
    """One method per Deedline Arcgis Search API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def item_search(
        self,
        q: str | None = None,
        num: int | None = None,
        start: int | None = None,
        bbox: str | None = None,
        f: str | None = None,
    ) -> dict[str, Any]:
        """GET /sharing/rest/search: Search ArcGIS items (datasets, services, maps) by keyword."""
        return _send(
            self._http.get,
            "/sharing/rest/search",
            params=_compact({"q": q, "num": num, "start": start, "bbox": bbox, "f": f}),
        )


class ParcelsNycApi:
    """One method per Deedline Parcels Nyc API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def list_lots(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/64uk-42ks.json: Tax lots of the municipal land-use dataset (borough, block, lot, owner, assessed value, coordinates)."""
        return _send(
            self._http.get,
            "/resource/64uk-42ks.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class ParcelsCookApi:
    """One method per Deedline Parcels Cook API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def list_parcels(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/pabr-t5kh.json: Parcel universe of the county assessor (parcel number, township, coordinates)."""
        return _send(
            self._http.get,
            "/resource/pabr-t5kh.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )

    def list_assessed_values(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/uzyt-m557.json: Assessed values by parcel number and year from the county assessor."""
        return _send(
            self._http.get,
            "/resource/uzyt-m557.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )

    def list_sales(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/wvhk-k5uv.json: Parcel sales of the county assessor (parcel number, sale date and price)."""
        return _send(
            self._http.get,
            "/resource/wvhk-k5uv.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class PermitsChicagoApi:
    """One method per Deedline Permits Chicago API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def list_permits(
        self,
        limit: int | None = None,
        offset: int | None = None,
        where: str | None = None,
        order: str | None = None,
    ) -> dict[str, Any]:
        """GET /resource/ydr8-5enu.json: Building permits of the city (permit number, type, status, issue date, street address)."""
        return _send(
            self._http.get,
            "/resource/ydr8-5enu.json",
            params=_compact(
                {"$limit": limit, "$offset": offset, "$where": where, "$order": order}
            ),
        )


class ZoningPortlandApi:
    """One method per Deedline Zoning Portland API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def list_zones(
        self, result_offset: int | None = None, result_record_count: int | None = None
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/Public/Zoning/MapServer/0/query: Zoning designation polygons of the city, attributes only."""
        return _send(
            self._http.get,
            "/arcgis/rest/services/Public/Zoning/MapServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "returnGeometry": "false",
                    "where": "1=1",
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                }
            ),
        )


class ZoningCharlotteApi:
    """One method per Deedline Zoning Charlotte API operation."""

    def __init__(self, http: Any) -> None:
        self._http = http

    def list_zones(
        self, result_offset: int | None = None, result_record_count: int | None = None
    ) -> dict[str, Any]:
        """GET /arcgis/rest/services/PLN/Zoning/MapServer/0/query: Zoning district polygons of the city, attributes only."""
        return _send(
            self._http.get,
            "/arcgis/rest/services/PLN/Zoning/MapServer/0/query",
            params=_compact(
                {
                    "f": "json",
                    "outFields": "*",
                    "returnGeometry": "false",
                    "where": "1=1",
                    "resultOffset": result_offset,
                    "resultRecordCount": result_record_count,
                }
            ),
        )

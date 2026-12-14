"""Tests of the Deedline client logic. SDK behavior is tested by the SDK plugin."""

import json

import httpx
import pytest
from scion_sdk.exceptions import RefusalError

from deedline_connector.api_client import (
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
from deedline_connector.connector_contracts import CONTRACTS

BASE = "https://provider.invalid"


def _client(handler):
    """A client over the mock transport: no test opens a socket."""
    return httpx.Client(base_url=BASE, transport=httpx.MockTransport(handler))


# (client class, method, HTTP verb, path as sent, arguments, query, body)
OPERATIONS = (
    (
        SocrataApi,
        "dataset_metadata",
        "get",
        "/api/views/1.json",
        {"dataset_id": "1"},
        {},
        None,
    ),
    (
        SocrataApi,
        "dataset_rows",
        "get",
        "/api/views/1/rows.json",
        {"dataset_id": "1", "max_row": 1, "offset": 1},
        {"maxRow": "1", "offset": "1"},
        None,
    ),
    (
        SocrataApi,
        "soda3_query",
        "get",
        "/resource/1.json",
        {"dataset_id": "1", "limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        SocrataCatalogApi,
        "catalog_search",
        "get",
        "/api/catalog/v1",
        {"q": "x", "limit": 1, "cursor": "x"},
        {"q": "x", "limit": "1", "cursor": "x"},
        None,
    ),
    (
        ArcgisApi,
        "service_info",
        "get",
        "/arcgis/rest/services/1/1/MapServer",
        {"service_name": "1", "service_type": "1", "f": "x"},
        {"f": "x"},
        None,
    ),
    (
        ArcgisApi,
        "feature_query",
        "get",
        "/arcgis/rest/services/1/1/MapServer/1/query",
        {
            "service_name": "1",
            "service_type": "1",
            "layer_id": "1",
            "where": "x",
            "object_ids": "x",
            "out_fields": "x",
            "out_sr": 1,
            "in_sr": 1,
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "return_geometry": True,
            "return_count_only": True,
            "result_offset": 1,
            "result_record_count": 1,
            "f": "x",
        },
        {
            "where": "x",
            "objectIds": "x",
            "outFields": "x",
            "outSR": "1",
            "inSR": "1",
            "geometry": "x",
            "geometryType": "x",
            "spatialRel": "x",
            "returnGeometry": "true",
            "returnCountOnly": "true",
            "resultOffset": "1",
            "resultRecordCount": "1",
            "f": "x",
        },
        None,
    ),
    (
        ArcgisSearchApi,
        "item_search",
        "get",
        "/sharing/rest/search",
        {"q": "x", "num": 1, "start": 1, "bbox": "x", "f": "x"},
        {"q": "x", "num": "1", "start": "1", "bbox": "x", "f": "x"},
        None,
    ),
    (
        ParcelsNycApi,
        "list_lots",
        "get",
        "/resource/64uk-42ks.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        ParcelsCookApi,
        "list_parcels",
        "get",
        "/resource/pabr-t5kh.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        ParcelsCookApi,
        "list_assessed_values",
        "get",
        "/resource/uzyt-m557.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        ParcelsCookApi,
        "list_sales",
        "get",
        "/resource/wvhk-k5uv.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        PermitsChicagoApi,
        "list_permits",
        "get",
        "/resource/ydr8-5enu.json",
        {"limit": 1, "offset": 1, "where": "x", "order": "x"},
        {"$limit": "1", "$offset": "1", "$where": "x", "$order": "x"},
        None,
    ),
    (
        ZoningPortlandApi,
        "list_zones",
        "get",
        "/arcgis/rest/services/Public/Zoning/MapServer/0/query",
        {"result_offset": 1, "result_record_count": 1},
        {
            "resultOffset": "1",
            "resultRecordCount": "1",
            "f": "json",
            "outFields": "*",
            "returnGeometry": "false",
            "where": "1=1",
        },
        None,
    ),
    (
        ZoningCharlotteApi,
        "list_zones",
        "get",
        "/arcgis/rest/services/PLN/Zoning/MapServer/0/query",
        {"result_offset": 1, "result_record_count": 1},
        {
            "resultOffset": "1",
            "resultRecordCount": "1",
            "f": "json",
            "outFields": "*",
            "returnGeometry": "false",
            "where": "1=1",
        },
        None,
    ),
)

# (status, refusal code) an error reply maps to
MAPPED = (
    (429, "RATE_LIMITED"),
    (401, "AUTH_FAILED"),
    (403, "AUTH_FAILED"),
    (404, "NOT_FOUND"),
    (400, "INVALID_ARGUMENT"),
    (422, "INVALID_ARGUMENT"),
)

# (failure, refusal code) a transport failure maps to
TRANSPORT = (
    (httpx.TimeoutException, "TIMEOUT"),
    (httpx.ConnectError, "UPSTREAM_UNAVAILABLE"),
)


# spec: CONN-DEEDLINE-CONNECTOR-R001
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R001")
@pytest.mark.parametrize("case", OPERATIONS)
def test_each_operation_calls_its_endpoint(case):
    client, name, verb, path, args, query, body = case
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    getattr(client(_client(handler)), name)(**args)
    (request,) = calls
    assert request.method == verb.upper()
    assert request.url.path == path
    assert dict(request.url.params) == query
    if body is None:
        assert request.content == b""
    else:
        assert json.loads(request.content) == body


# spec: CONN-DEEDLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R002")
@pytest.mark.parametrize("status,code", MAPPED)
def test_an_error_reply_refuses_with_its_typed_code(status, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        return httpx.Response(status, json={"error": "the provider refused the call"})

    client = SocrataApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-DEEDLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R002")
@pytest.mark.parametrize("failure,code", TRANSPORT)
def test_a_transport_failure_refuses_with_its_typed_code(failure, code):
    _, name, _, _, args, _, _ = OPERATIONS[0]

    def handler(request):
        raise failure("the provider never answered")

    client = SocrataApi(_client(handler))
    with pytest.raises(RefusalError) as error:
        getattr(client, name)(**args)
    assert error.value.reason == code


# spec: CONN-DEEDLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R002")
def test_every_contract_step_declares_its_refusals():
    for contract in CONTRACTS:
        for step in contract.steps:
            assert step.refusals, f"{contract.task}: {step.tool} declares no refusal"


# (client class, method, arguments with the path argument empty)
GUARDED = (
    (SocrataApi, "dataset_metadata", {"dataset_id": ""}),
    (SocrataApi, "dataset_rows", {"dataset_id": "", "max_row": 1, "offset": 1}),
    (
        SocrataApi,
        "soda3_query",
        {"dataset_id": "", "limit": 1, "offset": 1, "where": "x", "order": "x"},
    ),
    (ArcgisApi, "service_info", {"service_name": "", "service_type": "", "f": "x"}),
    (
        ArcgisApi,
        "feature_query",
        {
            "service_name": "",
            "service_type": "",
            "layer_id": "",
            "where": "x",
            "object_ids": "x",
            "out_fields": "x",
            "out_sr": 1,
            "in_sr": 1,
            "geometry": "x",
            "geometry_type": "x",
            "spatial_rel": "x",
            "return_geometry": True,
            "return_count_only": True,
            "result_offset": 1,
            "result_record_count": 1,
            "f": "x",
        },
    ),
)


# spec: CONN-DEEDLINE-CONNECTOR-R002
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R002")
@pytest.mark.parametrize("case", GUARDED)
def test_an_empty_id_refuses_with_not_found(case):
    client, name, args = case
    declared = {
        refusal.code
        for contract in CONTRACTS
        for step in contract.steps
        for refusal in step.refusals
    }
    assert "NOT_FOUND" in declared
    calls = []

    def handler(request):
        calls.append(request)
        return httpx.Response(200, json={"id": "1"})

    with pytest.raises(RefusalError) as error:
        getattr(client(_client(handler)), name)(**args)
    assert error.value.reason == "NOT_FOUND"
    assert calls == []

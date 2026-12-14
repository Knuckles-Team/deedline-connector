"""Tests of the typed record sources: each declared field map reads a recorded page.

The pages are trimmed copies of the documented reply shapes of the public datasets; no test
opens a socket.
"""

import pytest
from scion_sdk.ingest.source_metadata import META_KEY

from deedline_connector.connector_sources import SOURCES

PARCEL_LOTS = [
    {
        "address": "83-28 268 STREET",
        "bbl": "4087790057.00000000",
        "ownername": "SINGH, SEWAK",
        "assesstot": "70560.00000",
        "latitude": "40.7398727",
        "longitude": "-73.7016504",
        "zonedist1": "R2A",
    }
]
COOK_PARCELS = [
    {
        "pin": "29071070470000",
        "year": "2026",
        "township_name": "Thornton",
        "lat": "41.6302656261",
        "lon": "-87.6777307912",
    }
]
COOK_ASSESSED = [
    {
        "row_id": "322132100900002020",
        "pin": "32213210090000",
        "year": "2020",
        "board_tot": "3294",
    }
]
COOK_SALES = [
    {
        "row_id": "7446039",
        "pin": "20223260160000",
        "sale_date": "2023-01-12T00:00:00.000",
        "sale_price": "1000000",
        "deed_type": "Other",
    }
]
PERMITS = [
    {
        "permit_": "B101042273",
        "permit_type": "PERMIT - WRECKING/DEMOLITION",
        "permit_status": "COMPLETE",
        "issue_date": "2024-04-11T00:00:00.000",
        "street_number": "7123",
        "street_name": "SEELEY AVE",
    }
]


def _source(source_id):
    """The declared entry of one source id, with its own field map."""
    entries = [entry for meta in SOURCES for entry in meta[META_KEY]]
    return next(entry for entry in entries if entry["source_id"] == source_id)


def _mapped(source_id, page):
    """One declared record per row: the id from the declared id field, every mapped field read."""
    spec = _source(source_id)
    fields = spec["mapping"]["fields"]
    rows = []
    for row in page:
        identifier = row.get(spec["id_field"])
        assert identifier, (
            f"{source_id}: the declared id field {spec['id_field']!r} is absent from the row"
        )
        rows.append(
            (
                str(identifier),
                {name: row[path] for name, path in fields.items() if path in row},
            )
        )
    return spec, rows


# spec: CONN-DEEDLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R004")
def test_parcel_source_maps_the_declared_fields():
    spec, rows = _mapped("parcels_nyc_parcel_record", PARCEL_LOTS)
    assert spec["record_type"] == "ParcelRecord"
    ((identifier, record),) = rows
    assert identifier == "4087790057.00000000"
    assert record["ownername"] == "SINGH, SEWAK"
    assert record["assesstot"] == "70560.00000"
    assert (record["latitude"], record["longitude"]) == ("40.7398727", "-73.7016504")


# spec: CONN-DEEDLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R004")
def test_county_parcel_and_appraisal_sources_key_on_the_parcel_number():
    _, parcels = _mapped("parcels_cook_parcel_record_universe", COOK_PARCELS)
    assert parcels[0][0] == "29071070470000"
    assert parcels[0][1]["lon"] == "-87.6777307912"
    spec, assessed = _mapped("parcels_cook_parcel_record_assessed", COOK_ASSESSED)
    assert spec["record_type"] == "ParcelRecord"
    assert assessed[0][1]["pin"] == "32213210090000"
    assert assessed[0][1]["board_tot"] == "3294"


# spec: CONN-DEEDLINE-CONNECTOR-R006
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R006")
def test_permit_and_comparable_sources_map_their_fields():
    spec, permits = _mapped("permits_chicago_building_permit", PERMITS)
    assert spec["record_type"] == "BuildingPermit"
    assert permits[0][0] == "B101042273"
    assert permits[0][1]["permit_status"] == "COMPLETE"
    assert permits[0][1]["issue_date"].startswith("2024-04-11")
    spec, sales = _mapped("parcels_cook_sale_comparable", COOK_SALES)
    assert spec["record_type"] == "SaleComparable"
    assert sales[0][1]["pin"] == "20223260160000"
    assert sales[0][1]["sale_price"] == "1000000"
    assert sales[0][1]["sale_date"].startswith("2023-01-12")

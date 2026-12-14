"""Tests of the typed record sources: each declared field map reads a recorded page.

The pages are trimmed copies of the documented reply shapes of the public datasets; no test
opens a socket.
"""

import pytest
from scion_sdk.ingest.live_declaration import load_declaration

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


ZONING_PORTLAND = {
    "features": [
        {
            "attributes": {
                "OBJECTID": 1,
                "ZONE": "R5",
                "ZONE_DESC": "Single-Dwelling Residential 5,000",
                "CMP_DESC": "Single-Dwelling 5,000",
            }
        }
    ]
}
ZONING_CHARLOTTE = {
    "features": [
        {
            "attributes": {
                "OBJECTID": 7,
                "ZoneDes": "R-4",
                "ZoneClass": "Residential",
                "Overlay": "HD-O",
            }
        }
    ]
}

DECLARATION = load_declaration("deedline_connector")


def _dig(value, path):
    for part in path.split("."):
        value = value[part]
    return value


def _mapped(source_id, page):
    """The records a source declares for a page: the id by its own id path, the fields by the source's own map."""
    spec = DECLARATION.source(source_id)
    fields = DECLARATION.mapping_for(spec).fields
    rows = _dig(page, spec.records_path) if spec.records_path else page
    out = []
    for row in rows:
        identifier = _dig(row, spec.id_field)
        assert identifier, (
            f"{source_id}: the declared id path {spec.id_field!r} reads nothing"
        )
        out.append(
            (str(identifier), {name: _dig(row, path) for name, path in fields.items()})
        )
    return spec, out


# spec: CONN-DEEDLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R004")
def test_parcel_source_maps_the_declared_fields():
    spec, rows = _mapped("parcels_nyc_parcel_record", PARCEL_LOTS)
    assert spec.record_type == "ParcelRecord"
    ((identifier, record),) = rows
    assert identifier == "4087790057.00000000"
    assert record["parcel_number"] == identifier
    assert record["owner"] == "SINGH, SEWAK"
    assert record["appraised_value"] == "70560.00000"
    assert (record["latitude"], record["longitude"]) == ("40.7398727", "-73.7016504")


# spec: CONN-DEEDLINE-CONNECTOR-R004
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R004")
def test_each_parcel_source_keeps_its_own_field_map():
    ids = (
        "parcels_nyc_parcel_record",
        "parcels_cook_parcel_record_universe",
        "parcels_cook_parcel_record_assessed",
    )
    maps = {i: DECLARATION.mapping_for(DECLARATION.source(i)).fields for i in ids}
    assert maps[ids[0]]["parcel_number"] == "bbl"
    assert maps[ids[1]]["parcel_number"] == "pin"
    assert maps[ids[2]]["appraised_value"] == "board_tot"
    assert "appraised_value" not in maps[ids[1]]
    assert "ParcelRecord" not in DECLARATION.schema_mappings
    _, universe = _mapped(ids[1], COOK_PARCELS)
    assert universe[0][0] == "29071070470000"
    assert universe[0][1]["longitude"] == "-87.6777307912"
    _, assessed = _mapped(ids[2], COOK_ASSESSED)
    assert assessed[0][1]["parcel_number"] == "32213210090000"
    assert assessed[0][1]["appraised_value"] == "3294"


# spec: CONN-DEEDLINE-CONNECTOR-R005
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R005")
def test_zoning_sources_map_district_code_and_designation():
    spec, portland = _mapped("zoning_portland_zoning_district", ZONING_PORTLAND)
    assert spec.record_type == "ZoningDistrict"
    assert spec.id_field == "attributes.OBJECTID"
    assert portland[0][0] == "1"
    assert portland[0][1]["district_code"] == "R5"
    assert portland[0][1]["designation"] == "Single-Dwelling Residential 5,000"
    _, charlotte = _mapped("zoning_charlotte_zoning_district", ZONING_CHARLOTTE)
    assert charlotte[0][0] == "7"
    assert (charlotte[0][1]["district_code"], charlotte[0][1]["designation"]) == (
        "R-4",
        "Residential",
    )


# spec: CONN-DEEDLINE-CONNECTOR-R006
@pytest.mark.spec("CONN-DEEDLINE-CONNECTOR-R006")
def test_permit_and_comparable_sources_map_their_fields():
    spec, permits = _mapped("permits_chicago_building_permit", PERMITS)
    assert spec.record_type == "BuildingPermit"
    assert permits[0][0] == "B101042273"
    assert permits[0][1]["status"] == "COMPLETE"
    assert permits[0][1]["issue_date"].startswith("2024-04-11")
    spec, sales = _mapped("parcels_cook_sale_comparable", COOK_SALES)
    assert spec.record_type == "SaleComparable"
    assert sales[0][1]["parcel_number"] == "20223260160000"
    assert sales[0][1]["sale_price"] == "1000000"
    assert sales[0][1]["sale_date"].startswith("2023-01-12")

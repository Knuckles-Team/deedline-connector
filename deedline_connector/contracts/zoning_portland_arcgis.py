"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

ZONING_PORTLAND_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "zoning_portland-arcgis",
        (
            ToolStep(
                "zoning_portland_list_zones",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
ZONING_PORTLAND_ARCGIS_LINKS = (
    SurfaceLink(
        "zoning_portland-arcgis",
        tools=("zoning_portland_list_zones",),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

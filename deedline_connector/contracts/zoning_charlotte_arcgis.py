"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

ZONING_CHARLOTTE_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "zoning_charlotte-arcgis",
        (
            ToolStep(
                "zoning_charlotte_list_zones",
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
ZONING_CHARLOTTE_ARCGIS_LINKS = (
    SurfaceLink(
        "zoning_charlotte-arcgis",
        tools=("zoning_charlotte_list_zones",),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

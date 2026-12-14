"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

PARCELS_NYC_RESOURCE_CONTRACTS = (
    ToolUseContract(
        "parcels_nyc-resource",
        (
            ToolStep(
                "parcels_nyc_list_lots",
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
PARCELS_NYC_RESOURCE_LINKS = (
    SurfaceLink(
        "parcels_nyc-resource",
        tools=("parcels_nyc_list_lots",),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

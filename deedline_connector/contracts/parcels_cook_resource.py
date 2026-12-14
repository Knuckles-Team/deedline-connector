"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

PARCELS_COOK_RESOURCE_CONTRACTS = (
    ToolUseContract(
        "parcels_cook-resource",
        (
            ToolStep(
                "parcels_cook_list_parcels",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "parcels_cook_list_assessed_values",
                params=(),
                result=("id",),
                refusals=(
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "parcels_cook_list_sales",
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
PARCELS_COOK_RESOURCE_LINKS = (
    SurfaceLink(
        "parcels_cook-resource",
        tools=(
            "parcels_cook_list_parcels",
            "parcels_cook_list_assessed_values",
            "parcels_cook_list_sales",
        ),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

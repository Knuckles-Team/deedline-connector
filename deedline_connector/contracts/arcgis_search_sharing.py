"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

ARCGIS_SEARCH_SHARING_CONTRACTS = (
    ToolUseContract(
        "arcgis_search-sharing",
        (
            ToolStep(
                "arcgis_search_item_search",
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
ARCGIS_SEARCH_SHARING_LINKS = (
    SurfaceLink(
        "arcgis_search-sharing",
        tools=("arcgis_search_item_search",),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

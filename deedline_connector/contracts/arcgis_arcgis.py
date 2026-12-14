"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

ARCGIS_ARCGIS_CONTRACTS = (
    ToolUseContract(
        "arcgis-arcgis",
        (
            ToolStep(
                "arcgis_service_info",
                params=("service_name", "service_type"),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
            ToolStep(
                "arcgis_feature_query",
                params=("service_name", "service_type", "layer_id"),
                result=("id",),
                refusals=(
                    Refusal("NOT_FOUND", "no record has the id"),
                    Refusal("INVALID_ARGUMENT", "the upstream refused the arguments"),
                    Refusal("UPSTREAM_UNAVAILABLE", "the upstream is unreachable"),
                    Refusal("RATE_LIMITED", "the upstream rate limited the call"),
                    Refusal("TIMEOUT", "the call exceeded its bound"),
                ),
            ),
        ),
    ),
)
ARCGIS_ARCGIS_LINKS = (
    SurfaceLink(
        "arcgis-arcgis",
        tools=("arcgis_service_info", "arcgis_feature_query"),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

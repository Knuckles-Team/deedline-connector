"""One resource of the brief: its contract and its link."""

from scion_sdk.surface_contracts import Refusal, SurfaceLink, ToolStep, ToolUseContract

PERMITS_CHICAGO_RESOURCE_CONTRACTS = (
    ToolUseContract(
        "permits_chicago-resource",
        (
            ToolStep(
                "permits_chicago_list_permits",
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
PERMITS_CHICAGO_RESOURCE_LINKS = (
    SurfaceLink(
        "permits_chicago-resource",
        tools=("permits_chicago_list_permits",),
        prompts=("deedline-operator", "deedline-steward"),
        skills=("deedline-operations",),
    ),
)

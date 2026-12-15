"""Shared protocol and OpenRouter stub primitives for `wetwarehq/minds`."""

from common.openrouter_stub import run_mind_selftest
from common.protocol import (
    FormalizationTier,
    MindSpec,
    NonExecutableBoundaryError,
    OpenRouterEndpoint,
    OpenRouterStub,
    SelftestReport,
    format_form_entry,
    validate_spec,
)

__all__ = [
    "FormalizationTier",
    "MindSpec",
    "NonExecutableBoundaryError",
    "OpenRouterEndpoint",
    "OpenRouterStub",
    "SelftestReport",
    "format_form_entry",
    "run_mind_selftest",
    "validate_spec",
]

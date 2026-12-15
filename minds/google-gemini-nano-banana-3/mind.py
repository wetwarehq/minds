"""Mind formalization and `%OpenRouter.stub` for `google/gemini-nano-banana-3`."""

from __future__ import annotations

from common.openrouter_stub import run_mind_selftest
from common.protocol import (
    FormalizationTier,
    MindSpec,
    OpenRouterEndpoint,
    OpenRouterStub,
    SelftestReport,
)

OPENROUTER_STUB = OpenRouterStub(
    model_id='google/gemini-nano-banana-3',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-nano-banana-3-20261208',
    modality='text+image->text+image',
    input_modalities=('image', 'text'),
    output_modalities=('image', 'text'),
    context_length=131072,
    is_open_weight=False,
    prompt_price_per_m='1.50',
    completion_price_per_m='7.50',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'seed', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-nano-banana-3',
    model_id='google/gemini-nano-banana-3',
    name='Google: Nano Banana 3',
    provider='google',
    year=2026,
    spike='alpha-layers',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-nano-banana-3', spike='alpha-layers', endpoint='/api/v1/chat/completions', modality='text+image->text+image', dsm_shards=0>",
    capability_summary='Image generation and editing with native alpha transparency, layer decomposition, and object segmentation up to 8K.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-nano-banana-3', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

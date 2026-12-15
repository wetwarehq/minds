"""Mind formalization and `%OpenRouter.stub` for `google/gemini-3-pro-image-preview`."""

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
    model_id='google/gemini-3-pro-image-preview',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-3-pro-image-preview-20251120',
    modality='text+image->text+image',
    input_modalities=('image', 'text'),
    output_modalities=('image', 'text'),
    context_length=65536,
    is_open_weight=False,
    prompt_price_per_m='2.00',
    completion_price_per_m='12.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-3-pro-image-preview',
    model_id='google/gemini-3-pro-image-preview',
    name='Google: Nano Banana Pro (Gemini 3 Pro Image Preview)',
    provider='google',
    year=2025,
    spike='pro-image',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-3-pro-image-preview', spike='pro-image', endpoint='/api/v1/chat/completions', modality='text+image->text+image', dsm_shards=0>",
    capability_summary='High-precision production image generation (google/gemini-3-pro-image-preview).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-3-pro-image-preview', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

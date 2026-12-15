"""Mind formalization and `%OpenRouter.stub` for `google/gemini-2.5-flash-image`."""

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
    model_id='google/gemini-2.5-flash-image',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-2.5-flash-image',
    modality='text+image->text+image',
    input_modalities=('image', 'text'),
    output_modalities=('image', 'text'),
    context_length=32768,
    is_open_weight=False,
    prompt_price_per_m='0.30',
    completion_price_per_m='2.50',
    supported_parameters=('max_tokens', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-2-5-flash-image',
    model_id='google/gemini-2.5-flash-image',
    name='Google: Nano Banana (Gemini 2.5 Flash Image)',
    provider='google',
    year=2025,
    spike='fast-image',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-2.5-flash-image', spike='fast-image', endpoint='/api/v1/chat/completions', modality='text+image->text+image', dsm_shards=0>",
    capability_summary='High-throughput low-latency image synthesis (google/gemini-2.5-flash-image).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-2.5-flash-image', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `google/gemini-omni-1.2-flash`."""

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
    model_id='google/gemini-omni-1.2-flash',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-omni-1.2-flash-20261105',
    modality='text+image+video->text+video',
    input_modalities=('text', 'image', 'video'),
    output_modalities=('text', 'video'),
    context_length=131072,
    is_open_weight=False,
    prompt_price_per_m='1.50',
    completion_price_per_m='9.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'seed', 'temperature', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-omni-1-2-flash',
    model_id='google/gemini-omni-1.2-flash',
    name='Google: Gemini Omni 1.2 Flash',
    provider='google',
    year=2026,
    spike='omni-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-omni-1.2-flash', spike='omni-video', endpoint='/api/v1/chat/completions', modality='text+image+video->text+video', dsm_shards=0>",
    capability_summary='Native multimodal video generation and editing up to 15 seconds with synchronized audio.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-omni-1.2-flash', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

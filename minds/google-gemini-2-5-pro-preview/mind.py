"""Mind formalization and `%OpenRouter.stub` for `google/gemini-2.5-pro-preview`."""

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
    model_id='google/gemini-2.5-pro-preview',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-2.5-pro-preview-06-05',
    modality='text+image+file+audio->text',
    input_modalities=('file', 'image', 'text', 'audio'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='1.25',
    completion_price_per_m='10.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-2-5-pro-preview',
    model_id='google/gemini-2.5-pro-preview',
    name='Google: Gemini 2.5 Pro Preview 06-05',
    provider='google',
    year=2025,
    spike='fast-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-2.5-pro-preview', spike='fast-agent', endpoint='/api/v1/chat/completions', modality='text+image+file+audio->text', dsm_shards=0>",
    capability_summary='Low-latency cost-efficient execution for high-frequency agent loops.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-2.5-pro-preview', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

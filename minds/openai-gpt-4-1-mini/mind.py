"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-4.1-mini`."""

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
    model_id='openai/gpt-4.1-mini',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-4.1-mini-2025-04-14',
    modality='text+image+file->text',
    input_modalities=('image', 'text', 'file'),
    output_modalities=('text',),
    context_length=1047576,
    is_open_weight=False,
    prompt_price_per_m='0.40',
    completion_price_per_m='1.60',
    supported_parameters=('max_completion_tokens', 'max_tokens', 'response_format', 'seed', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=('openai/gpt-4.1-mini:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-4-1-mini',
    model_id='openai/gpt-4.1-mini',
    name='OpenAI: GPT-4.1 Mini',
    provider='openai',
    year=2025,
    spike='fast-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-4.1-mini', spike='fast-agent', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Low-latency cost-efficient execution for high-frequency agent loops.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-4.1-mini', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

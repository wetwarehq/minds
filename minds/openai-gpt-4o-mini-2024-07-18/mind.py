"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-4o-mini-2024-07-18`."""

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
    model_id='openai/gpt-4o-mini-2024-07-18',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-4o-mini-2024-07-18',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=128000,
    is_open_weight=False,
    prompt_price_per_m='0.15',
    completion_price_per_m='0.60',
    supported_parameters=('frequency_penalty', 'logit_bias', 'logprobs', 'max_tokens', 'prediction', 'presence_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_logprobs', 'top_p', 'web_search_options'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-4o-mini-2024-07-18',
    model_id='openai/gpt-4o-mini-2024-07-18',
    name='OpenAI: GPT-4o-mini (2024-07-18)',
    provider='openai',
    year=2024,
    spike='fast-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-4o-mini-2024-07-18', spike='fast-agent', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Low-latency cost-efficient execution for high-frequency agent loops.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-4o-mini-2024-07-18', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

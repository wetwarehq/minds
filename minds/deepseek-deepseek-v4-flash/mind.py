"""Mind formalization and `%OpenRouter.stub` for `deepseek/deepseek-v4-flash`."""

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
    model_id='deepseek/deepseek-v4-flash',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='deepseek/deepseek-v4-flash-20260423',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='0.09',
    completion_price_per_m='0.18',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='deepseek-deepseek-v4-flash',
    model_id='deepseek/deepseek-v4-flash',
    name='DeepSeek: DeepSeek V4 Flash 0423',
    provider='deepseek',
    year=2026,
    spike='fast-open',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='deepseek/deepseek-v4-flash', spike='fast-open', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='High-throughput open-weight reasoning and tool execution.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/deepseek/deepseek-v4-flash', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

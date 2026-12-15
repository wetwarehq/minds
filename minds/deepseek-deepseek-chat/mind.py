"""Mind formalization and `%OpenRouter.stub` for `deepseek/deepseek-chat`."""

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
    model_id='deepseek/deepseek-chat',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='deepseek/deepseek-chat-v3',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=163840,
    is_open_weight=True,
    prompt_price_per_m='0.32',
    completion_price_per_m='0.89',
    supported_parameters=('frequency_penalty', 'logit_bias', 'max_tokens', 'min_p', 'presence_penalty', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='deepseek-deepseek-chat',
    model_id='deepseek/deepseek-chat',
    name='DeepSeek: DeepSeek V3',
    provider='deepseek',
    year=2024,
    spike='open-dense',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='deepseek/deepseek-chat', spike='open-dense', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Open-weight self-hostable general instruction and reasoning model.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/deepseek/deepseek-chat', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `amazon/ergo-1.0`."""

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
    model_id='amazon/ergo-1.0',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='amazon/ergo-1.0-20261201',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='1.00',
    completion_price_per_m='3.00',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('amazon/ergo-1.0:tee',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='amazon-ergo-1-0',
    model_id='amazon/ergo-1.0',
    name='Amazon Ergo',
    provider='amazon',
    year=2026,
    spike='enterprise-moe',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='amazon/ergo-1.0', spike='enterprise-moe', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Open-weight 1.1T/55B-active enterprise agentic and software-engineering MoE.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/amazon/ergo-1.0', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

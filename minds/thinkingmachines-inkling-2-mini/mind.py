"""Mind formalization and `%OpenRouter.stub` for `thinkingmachines/inkling-2-mini`."""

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
    model_id='thinkingmachines/inkling-2-mini',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='thinkingmachines/inkling-2-mini-20261120',
    modality='text+image->text',
    input_modalities=('text', 'image'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='0.07',
    completion_price_per_m='0.30',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('thinkingmachines/inkling-2-mini:tee',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='thinkingmachines-inkling-2-mini',
    model_id='thinkingmachines/inkling-2-mini',
    name='Thinking Machines: Inkling 2 Mini',
    provider='thinkingmachines',
    year=2026,
    spike='looped-moe',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='thinkingmachines/inkling-2-mini', spike='looped-moe', endpoint='/api/v1/chat/completions', modality='text+image->text', dsm_shards=0>",
    capability_summary='Open-weight 26.4B/3.4B-active looped transformer running shared middle layers 3x per token.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/thinkingmachines/inkling-2-mini', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

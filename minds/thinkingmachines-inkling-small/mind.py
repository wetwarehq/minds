"""Mind formalization and `%OpenRouter.stub` for `thinkingmachines/inkling-small`."""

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
    model_id='thinkingmachines/inkling-small',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='thinkingmachines/inkling-small-20260730',
    modality='text+image+audio->text',
    input_modalities=('text', 'image', 'audio'),
    output_modalities=('text',),
    context_length=524288,
    is_open_weight=True,
    prompt_price_per_m='0.45',
    completion_price_per_m='1.20',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'seed', 'stop', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=('thinkingmachines/inkling-small:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='thinkingmachines-inkling-small',
    model_id='thinkingmachines/inkling-small',
    name='Thinking Machines: Inkling Small',
    provider='thinkingmachines',
    year=2026,
    spike='open-dense',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='thinkingmachines/inkling-small', spike='open-dense', endpoint='/api/v1/chat/completions', modality='text+image+audio->text', dsm_shards=0>",
    capability_summary='Open-weight self-hostable general instruction and reasoning model.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/thinkingmachines/inkling-small', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

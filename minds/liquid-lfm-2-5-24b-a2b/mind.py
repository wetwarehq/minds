"""Mind formalization and `%OpenRouter.stub` for `liquid/lfm-2.5-24b-a2b`."""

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
    model_id='liquid/lfm-2.5-24b-a2b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='liquid/lfm-2.5-24b-a2b-20261012',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=128000,
    is_open_weight=True,
    prompt_price_per_m='0.05',
    completion_price_per_m='0.70',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='liquid-lfm-2-5-24b-a2b',
    model_id='liquid/lfm-2.5-24b-a2b',
    name='LiquidAI: LFM2.5-24B-A2B',
    provider='liquid',
    year=2026,
    spike='liquid-moe',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='liquid/lfm-2.5-24b-a2b', spike='liquid-moe', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='24B/2B-active Liquid Foundation Model for efficient on-device/edge reasoning.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/liquid/lfm-2.5-24b-a2b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

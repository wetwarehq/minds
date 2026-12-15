"""Mind formalization and `%OpenRouter.stub` for `anthropic/claude-opus-4.1`."""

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
    model_id='anthropic/claude-opus-4.1',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='anthropic/claude-4.1-opus-20250805',
    modality='text+image+file->text',
    input_modalities=('image', 'text', 'file'),
    output_modalities=('text',),
    context_length=200000,
    is_open_weight=False,
    prompt_price_per_m='15.00',
    completion_price_per_m='75.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'stop', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=('anthropic/claude-opus-4.1:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='anthropic-claude-opus-4-1',
    model_id='anthropic/claude-opus-4.1',
    name='Anthropic: Claude Opus 4.1',
    provider='anthropic',
    year=2025,
    spike='deep-reasoning',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='anthropic/claude-opus-4.1', spike='deep-reasoning', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='High-compute flagship reasoning for hardest multi-step work.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/anthropic/claude-opus-4.1', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

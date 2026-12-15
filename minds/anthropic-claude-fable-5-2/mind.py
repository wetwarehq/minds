"""Mind formalization and `%OpenRouter.stub` for `anthropic/claude-fable-5.2`."""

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
    model_id='anthropic/claude-fable-5.2',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='anthropic/claude-fable-5.2-20261109',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='8.00',
    completion_price_per_m='40.00',
    supported_parameters=('include_reasoning', 'max_completion_tokens', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'stop', 'structured_outputs', 'tool_choice', 'tools', 'verbosity'),
    variants=('anthropic/claude-fable-5.2:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='anthropic-claude-fable-5-2',
    model_id='anthropic/claude-fable-5.2',
    name='Anthropic: Claude Fable 5.2',
    provider='anthropic',
    year=2026,
    spike='migrations',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='anthropic/claude-fable-5.2', spike='migrations', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary="Anthropic's strongest public flagship for multi-hour open-ended software migrations and hardest technical reasoning.",
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/anthropic/claude-fable-5.2', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

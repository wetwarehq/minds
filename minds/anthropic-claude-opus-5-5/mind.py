"""Mind formalization and `%OpenRouter.stub` for `anthropic/claude-opus-5.5`."""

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
    model_id='anthropic/claude-opus-5.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='anthropic/claude-opus-5.5-20260921',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='4.00',
    completion_price_per_m='20.00',
    supported_parameters=('include_reasoning', 'max_completion_tokens', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'stop', 'structured_outputs', 'tool_choice', 'tools', 'verbosity'),
    variants=('anthropic/claude-opus-5.5:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='anthropic-claude-opus-5-5',
    model_id='anthropic/claude-opus-5.5',
    name='Anthropic: Claude Opus 5.5',
    provider='anthropic',
    year=2026,
    spike='codebases',
    tier=FormalizationTier.EXECUTABLE,
    formalism="M = <id='anthropic/claude-opus-5.5', spike='codebases', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=1>",
    capability_summary='Empirically DSM-VI-AI sharded flagship excelling at multi-step changes in large codebases and parametric CAD (96.2% BenchCAD).',
    faithfulness_boundary='Empirically polygraphed via committed DSM-VI-AI shards (exact SHA-256 contentHash and clinical invariants verified offline) plus offline-validated OpenRouter request stub; live inference remains bounded by OPENROUTER_API_KEY and remote weights.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=('dsm6ai:anthropic-claude-opus-5-5',),
    references=('https://openrouter.ai/anthropic/claude-opus-5.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

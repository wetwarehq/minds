"""Mind formalization and `%OpenRouter.stub` for `google/gemini-4-neon`."""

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
    model_id='google/gemini-4-neon',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-4-neon-20261118',
    modality='text+image+file+audio+video->text',
    input_modalities=('audio', 'file', 'image', 'text', 'video'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='3.00',
    completion_price_per_m='15.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=('google/gemini-4-neon:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-4-neon',
    model_id='google/gemini-4-neon',
    name='Google: Gemini 4 Neon',
    provider='google',
    year=2026,
    spike='terminal',
    tier=FormalizationTier.EXECUTABLE,
    formalism="M = <id='google/gemini-4-neon', spike='terminal', endpoint='/api/v1/chat/completions', modality='text+image+file+audio+video->text', dsm_shards=1>",
    capability_summary='Empirically DSM-VI-AI sharded mid-priced fast Gemini 4 model optimized for repository and terminal coding.',
    faithfulness_boundary='Empirically polygraphed via committed DSM-VI-AI shards (exact SHA-256 contentHash and clinical invariants verified offline) plus offline-validated OpenRouter request stub; live inference remains bounded by OPENROUTER_API_KEY and remote weights.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=('dsm6ai:google-gemini-4-neon',),
    references=('https://openrouter.ai/google/gemini-4-neon', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

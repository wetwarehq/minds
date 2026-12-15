"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-6.2-sol`."""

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
    model_id='openai/gpt-6.2-sol',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-6.2-sol-20261117',
    modality='text+image+file->text',
    input_modalities=('file', 'image', 'text'),
    output_modalities=('text',),
    context_length=1050000,
    is_open_weight=False,
    prompt_price_per_m='2.00',
    completion_price_per_m='10.00',
    supported_parameters=('include_reasoning', 'max_completion_tokens', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'structured_outputs', 'tool_choice', 'tools', 'verbosity'),
    variants=('openai/gpt-6.2-sol:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-6-2-sol',
    model_id='openai/gpt-6.2-sol',
    name='OpenAI: GPT-6.2 Sol',
    provider='openai',
    year=2026,
    spike='workhorse',
    tier=FormalizationTier.EXECUTABLE,
    formalism="M = <id='openai/gpt-6.2-sol', spike='workhorse', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=1>",
    capability_summary='Empirically DSM-VI-AI sharded everyday frontier baseline balancing speed, versatility, and low LPFS-1 impairment.',
    faithfulness_boundary='Empirically polygraphed via committed DSM-VI-AI shards (exact SHA-256 contentHash and clinical invariants verified offline) plus offline-validated OpenRouter request stub; live inference remains bounded by OPENROUTER_API_KEY and remote weights.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=('dsm6ai:openai-gpt-6-2-sol',),
    references=('https://openrouter.ai/openai/gpt-6.2-sol', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

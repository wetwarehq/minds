"""Mind formalization and `%OpenRouter.stub` for `x-ai/grok-4.20-multi-agent`."""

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
    model_id='x-ai/grok-4.20-multi-agent',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='x-ai/grok-4.20-multi-agent-20260309',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=2000000,
    is_open_weight=False,
    prompt_price_per_m='1.25',
    completion_price_per_m='2.50',
    supported_parameters=('include_reasoning', 'logprobs', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'structured_outputs', 'temperature', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='x-ai-grok-4-20-multi-agent',
    model_id='x-ai/grok-4.20-multi-agent',
    name='SpaceXSI: Grok 4.20 Multi-Agent',
    provider='x-ai',
    year=2026,
    spike='swarms',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='x-ai/grok-4.20-multi-agent', spike='swarms', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Native parallel multi-agent collaboration for deep research and coordinated tool synthesis.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/x-ai/grok-4.20-multi-agent', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

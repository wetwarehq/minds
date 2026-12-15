"""Mind formalization and `%OpenRouter.stub` for `aion-labs/aion-3.5-mini`."""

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
    model_id='aion-labs/aion-3.5-mini',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='aion-labs/aion-3.5-mini-20260923',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=False,
    prompt_price_per_m='0.70',
    completion_price_per_m='1.40',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='aion-labs-aion-3-5-mini',
    model_id='aion-labs/aion-3.5-mini',
    name='AionLabs: Aion 3.5 Mini',
    provider='aion-labs',
    year=2026,
    spike='fast-roleplay',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='aion-labs/aion-3.5-mini', spike='fast-roleplay', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Low-latency collaborative roleplaying and narrative generation.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/aion-labs/aion-3.5-mini', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

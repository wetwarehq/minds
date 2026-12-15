"""Mind formalization and `%OpenRouter.stub` for `upstage/solar-pro-4-contributor`."""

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
    model_id='upstage/solar-pro-4-contributor',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='upstage/solar-pro-4-contributor-20261125',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=524288,
    is_open_weight=False,
    prompt_price_per_m='0.09',
    completion_price_per_m='0.36',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='upstage-solar-pro-4-contributor',
    model_id='upstage/solar-pro-4-contributor',
    name='Upstage: Solar Pro 4 Contributor',
    provider='upstage',
    year=2026,
    spike='deep-reasoning',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='upstage/solar-pro-4-contributor', spike='deep-reasoning', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='High-compute flagship reasoning for hardest multi-step work.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/upstage/solar-pro-4-contributor', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

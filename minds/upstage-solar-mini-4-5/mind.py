"""Mind formalization and `%OpenRouter.stub` for `upstage/solar-mini-4-5`."""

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
    model_id='upstage/solar-mini-4-5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='upstage/solar-mini-4-5-20261125',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=524288,
    is_open_weight=False,
    prompt_price_per_m='0.01',
    completion_price_per_m='0.04',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='upstage-solar-mini-4-5',
    model_id='upstage/solar-mini-4-5',
    name='Upstage: Solar Mini 4.5',
    provider='upstage',
    year=2026,
    spike='fast-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='upstage/solar-mini-4-5', spike='fast-agent', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Low-latency cost-efficient execution for high-frequency agent loops.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/upstage/solar-mini-4-5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

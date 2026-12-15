"""Mind formalization and `%OpenRouter.stub` for `minimax/minimax-m2.5`."""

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
    model_id='minimax/minimax-m2.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='minimax/minimax-m2.5-20260211',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=65536,
    is_open_weight=True,
    prompt_price_per_m='0.30',
    completion_price_per_m='1.20',
    supported_parameters=('include_reasoning', 'logprobs', 'max_tokens', 'reasoning', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='minimax-minimax-m2-5',
    model_id='minimax/minimax-m2.5',
    name='MiniMax: MiniMax M2.5',
    provider='minimax',
    year=2026,
    spike='fast-open',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='minimax/minimax-m2.5', spike='fast-open', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='High-throughput open-weight reasoning and tool execution.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/minimax/minimax-m2.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

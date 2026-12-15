"""Mind formalization and `%OpenRouter.stub` for `sakana/fugu-ultra-v2`."""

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
    model_id='sakana/fugu-ultra-v2',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='sakana/fugu-ultra-v2-20260911',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='5.00',
    completion_price_per_m='30.00',
    supported_parameters=('include_reasoning', 'reasoning', 'reasoning_effort', 'structured_outputs', 'tool_choice', 'tools', 'web_search_options'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='sakana-fugu-ultra-v2',
    model_id='sakana/fugu-ultra-v2',
    name='Sakana: Fugu Ultra v2',
    provider='sakana',
    year=2026,
    spike='orchestration',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='sakana/fugu-ultra-v2', spike='orchestration', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Learned multi-agent orchestration system coordinating multiple specialist models.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/sakana/fugu-ultra-v2', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

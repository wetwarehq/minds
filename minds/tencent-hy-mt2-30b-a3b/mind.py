"""Mind formalization and `%OpenRouter.stub` for `tencent/hy-mt2-30b-a3b`."""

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
    model_id='tencent/hy-mt2-30b-a3b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='tencent/hy-mt2-30b-a3b-20260521',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=8192,
    is_open_weight=True,
    prompt_price_per_m='0.07',
    completion_price_per_m='0.29',
    supported_parameters=('max_completion_tokens', 'max_tokens', 'response_format', 'stop', 'structured_outputs', 'temperature'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='tencent-hy-mt2-30b-a3b',
    model_id='tencent/hy-mt2-30b-a3b',
    name='Tencent: Hy-MT2-30B-A3B',
    provider='tencent',
    year=2026,
    spike='translation-moe',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='tencent/hy-mt2-30b-a3b', spike='translation-moe', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='30B/3B-active MoE specialist for contextual, glossary-bound translation.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/tencent/hy-mt2-30b-a3b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

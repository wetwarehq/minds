"""Mind formalization and `%OpenRouter.stub` for `tencent/hy-mt2-1.8b`."""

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
    model_id='tencent/hy-mt2-1.8b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='tencent/hy-mt2-1.8b-20260521',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=8192,
    is_open_weight=True,
    prompt_price_per_m='0.04',
    completion_price_per_m='0.18',
    supported_parameters=('max_completion_tokens', 'max_tokens', 'stop', 'temperature'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='tencent-hy-mt2-1-8b',
    model_id='tencent/hy-mt2-1.8b',
    name='Tencent: Hy-MT2-1.8B',
    provider='tencent',
    year=2026,
    spike='translation',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='tencent/hy-mt2-1.8b', spike='translation', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Compact 1.8B translation specialist across 33 language pairs, 5 Chinese dialects, and glossary-guided workflows.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/tencent/hy-mt2-1.8b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

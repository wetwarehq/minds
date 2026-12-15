"""Mind formalization and `%OpenRouter.stub` for `mongodb/rerank-2.5`."""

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
    model_id='mongodb/rerank-2.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.RERANK,
    canonical_slug='voyageai/rerank-2.5-20260727',
    modality='text->rerank',
    input_modalities=('text',),
    output_modalities=('rerank',),
    context_length=32000,
    is_open_weight=False,
    prompt_price_per_m='0.05',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='mongodb-rerank-2-5',
    model_id='mongodb/rerank-2.5',
    name='VoyageAI by MongoDB: rerank-2.5',
    provider='mongodb',
    year=2026,
    spike='rerank',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='mongodb/rerank-2.5', spike='rerank', endpoint='/api/v1/rerank', modality='text->rerank', dsm_shards=0>",
    capability_summary='Semantic query-document reranking specialist (mongodb/rerank-2.5).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/mongodb/rerank-2.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

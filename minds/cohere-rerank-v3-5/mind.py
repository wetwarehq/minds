"""Mind formalization and `%OpenRouter.stub` for `cohere/rerank-v3.5`."""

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
    model_id='cohere/rerank-v3.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.RERANK,
    canonical_slug='cohere/rerank-v3.5',
    modality='text->rerank',
    input_modalities=('text',),
    output_modalities=('rerank',),
    context_length=4096,
    is_open_weight=False,
    prompt_price_per_m='0.00',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='cohere-rerank-v3-5',
    model_id='cohere/rerank-v3.5',
    name='Cohere: Rerank v3.5',
    provider='cohere',
    year=2026,
    spike='rerank',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='cohere/rerank-v3.5', spike='rerank', endpoint='/api/v1/rerank', modality='text->rerank', dsm_shards=0>",
    capability_summary='Semantic query-document reranking specialist (cohere/rerank-v3.5).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/cohere/rerank-v3.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `nvidia/nemotron-3.5-rerank-8b`."""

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
    model_id='nvidia/nemotron-3.5-rerank-8b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.RERANK,
    canonical_slug='nvidia/nemotron-3.5-rerank-8b-20261021',
    modality='text+image->rerank',
    input_modalities=('text', 'image'),
    output_modalities=('rerank',),
    context_length=32768,
    is_open_weight=False,
    prompt_price_per_m='0.05',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=('nvidia/nemotron-3.5-rerank-8b:free',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='nvidia-nemotron-3-5-rerank-8b',
    model_id='nvidia/nemotron-3.5-rerank-8b',
    name='NVIDIA: Nemotron 3.5 Rerank 8B',
    provider='nvidia',
    year=2026,
    spike='pro-rerank',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='nvidia/nemotron-3.5-rerank-8b', spike='pro-rerank', endpoint='/api/v1/rerank', modality='text+image->rerank', dsm_shards=0>",
    capability_summary='High-precision RAG document reranker (nvidia/nemotron-3.5-rerank-8b).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/nvidia/nemotron-3.5-rerank-8b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

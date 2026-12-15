"""Mind formalization and `%OpenRouter.stub` for `qwen/qwen3-reranker-0.6b`."""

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
    model_id='qwen/qwen3-reranker-0.6b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.RERANK,
    canonical_slug='qwen/qwen3-reranker-0.6b',
    modality='text->rerank',
    input_modalities=('text',),
    output_modalities=('rerank',),
    context_length=32768,
    is_open_weight=True,
    prompt_price_per_m='0.20',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='qwen-qwen3-reranker-0-6b',
    model_id='qwen/qwen3-reranker-0.6b',
    name='Qwen3 Reranker 0.6B',
    provider='qwen',
    year=2026,
    spike='fast-rerank',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='qwen/qwen3-reranker-0.6b', spike='fast-rerank', endpoint='/api/v1/rerank', modality='text->rerank', dsm_shards=0>",
    capability_summary='Low-latency retrieval reranker (qwen/qwen3-reranker-0.6b).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/qwen/qwen3-reranker-0.6b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

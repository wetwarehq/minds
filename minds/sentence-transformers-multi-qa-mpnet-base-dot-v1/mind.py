"""Mind formalization and `%OpenRouter.stub` for `sentence-transformers/multi-qa-mpnet-base-dot-v1`."""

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
    model_id='sentence-transformers/multi-qa-mpnet-base-dot-v1',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.EMBEDDINGS,
    canonical_slug='sentence-transformers/multi-qa-mpnet-base-dot-v1-20251117',
    modality='text->embeddings',
    input_modalities=('text',),
    output_modalities=('embeddings',),
    context_length=512,
    is_open_weight=True,
    prompt_price_per_m='0.0050',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='sentence-transformers-multi-qa-mpnet-base-dot-v1',
    model_id='sentence-transformers/multi-qa-mpnet-base-dot-v1',
    name='Sentence Transformers: multi-qa-mpnet-base-dot-v1',
    provider='sentence-transformers',
    year=2025,
    spike='compact-embed',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='sentence-transformers/multi-qa-mpnet-base-dot-v1', spike='compact-embed', endpoint='/api/v1/embeddings', modality='text->embeddings', dsm_shards=0>",
    capability_summary='Lightweight low-dimension dense text embeddings (sentence-transformers/multi-qa-mpnet-base-dot-v1).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/sentence-transformers/multi-qa-mpnet-base-dot-v1', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `intfloat/multilingual-e5-large`."""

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
    model_id='intfloat/multilingual-e5-large',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.EMBEDDINGS,
    canonical_slug='intfloat/multilingual-e5-large-20251117',
    modality='text->embeddings',
    input_modalities=('text',),
    output_modalities=('embeddings',),
    context_length=512,
    is_open_weight=True,
    prompt_price_per_m='0.01',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='intfloat-multilingual-e5-large',
    model_id='intfloat/multilingual-e5-large',
    name='Intfloat: Multilingual-E5-Large',
    provider='intfloat',
    year=2025,
    spike='multilingual-embed',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='intfloat/multilingual-e5-large', spike='multilingual-embed', endpoint='/api/v1/embeddings', modality='text->embeddings', dsm_shards=0>",
    capability_summary='Cross-lingual dense vector retrieval (intfloat/multilingual-e5-large).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/intfloat/multilingual-e5-large', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `cohere/embed-multilingual-v3.0`."""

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
    model_id='cohere/embed-multilingual-v3.0',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.EMBEDDINGS,
    canonical_slug='cohere/embed-multilingual-v3.0-20261203',
    modality='text->embeddings',
    input_modalities=('text',),
    output_modalities=('embeddings',),
    context_length=512,
    is_open_weight=False,
    prompt_price_per_m='0.10',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='cohere-embed-multilingual-v3-0',
    model_id='cohere/embed-multilingual-v3.0',
    name='Cohere: Embed Multilingual v3',
    provider='cohere',
    year=2026,
    spike='multilingual-embed',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='cohere/embed-multilingual-v3.0', spike='multilingual-embed', endpoint='/api/v1/embeddings', modality='text->embeddings', dsm_shards=0>",
    capability_summary='Cross-lingual dense vector retrieval (cohere/embed-multilingual-v3.0).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/cohere/embed-multilingual-v3.0', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

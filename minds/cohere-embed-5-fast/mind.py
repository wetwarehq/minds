"""Mind formalization and `%OpenRouter.stub` for `cohere/embed-5-fast`."""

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
    model_id='cohere/embed-5-fast',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.EMBEDDINGS,
    canonical_slug='cohere/embed-5-fast-20261029',
    modality='text+image->embeddings',
    input_modalities=('text', 'image'),
    output_modalities=('embeddings',),
    context_length=128000,
    is_open_weight=False,
    prompt_price_per_m='0.08',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='cohere-embed-5-fast',
    model_id='cohere/embed-5-fast',
    name='Cohere: Embed 5 Fast',
    provider='cohere',
    year=2026,
    spike='multimodal-embed',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='cohere/embed-5-fast', spike='multimodal-embed', endpoint='/api/v1/embeddings', modality='text+image->embeddings', dsm_shards=0>",
    capability_summary='Shared text/image/document vector space (cohere/embed-5-fast).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/cohere/embed-5-fast', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

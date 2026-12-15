"""Mind formalization and `%OpenRouter.stub` for `perplexity/pplx-embed-v2-context-0.6b`."""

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
    model_id='perplexity/pplx-embed-v2-context-0.6b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.EMBEDDINGS,
    canonical_slug='perplexity/pplx-embed-v2-context-0.6b-20261120',
    modality='text+image->embeddings',
    input_modalities=('text', 'image'),
    output_modalities=('embeddings',),
    context_length=32000,
    is_open_weight=True,
    prompt_price_per_m='0.02',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='perplexity-pplx-embed-v2-context-0-6b',
    model_id='perplexity/pplx-embed-v2-context-0.6b',
    name='Perplexity: Embed V2 Context 0.6B',
    provider='perplexity',
    year=2026,
    spike='multimodal-embed',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='perplexity/pplx-embed-v2-context-0.6b', spike='multimodal-embed', endpoint='/api/v1/embeddings', modality='text+image->embeddings', dsm_shards=0>",
    capability_summary='Shared text/image/document vector space (perplexity/pplx-embed-v2-context-0.6b).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/perplexity/pplx-embed-v2-context-0.6b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

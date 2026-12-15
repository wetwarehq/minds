"""Mind formalization and `%OpenRouter.stub` for `openai/text-embedding-ada-002`."""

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
    model_id='openai/text-embedding-ada-002',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.EMBEDDINGS,
    canonical_slug='openai/text-embedding-ada-002',
    modality='text->embeddings',
    input_modalities=('text',),
    output_modalities=('embeddings',),
    context_length=8192,
    is_open_weight=False,
    prompt_price_per_m='0.10',
    completion_price_per_m='0.00',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-text-embedding-ada-002',
    model_id='openai/text-embedding-ada-002',
    name='OpenAI: Text Embedding Ada 002',
    provider='openai',
    year=2025,
    spike='dense-embed',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/text-embedding-ada-002', spike='dense-embed', endpoint='/api/v1/embeddings', modality='text->embeddings', dsm_shards=0>",
    capability_summary='High-dimensional semantic retrieval embeddings (openai/text-embedding-ada-002).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/text-embedding-ada-002', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

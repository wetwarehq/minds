"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-image-2.6-sunburst`."""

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
    model_id='openai/gpt-image-2.6-sunburst',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='openai/gpt-image-2.6-sunburst',
    modality='text+image->image',
    input_modalities=('text', 'image'),
    output_modalities=('image',),
    context_length=0,
    is_open_weight=False,
    prompt_price_per_m='n/a',
    completion_price_per_m='n/a',
    supported_parameters=('aspect_ratio', 'background', 'input_references', 'n', 'output_compression', 'output_format', 'quality'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-image-2-6-sunburst',
    model_id='openai/gpt-image-2.6-sunburst',
    name='OpenAI: GPT Image 2.6 Sunburst',
    provider='openai',
    year=2026,
    spike='dense-layouts',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-image-2.6-sunburst', spike='dense-layouts', endpoint='/api/v1/images/generations', modality='text+image->image', dsm_shards=0>",
    capability_summary='Precision image generation and editing optimized for text-heavy layouts, dense compositions, and multi-turn consistency.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-image-2.6-sunburst', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

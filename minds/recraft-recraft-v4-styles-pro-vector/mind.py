"""Mind formalization and `%OpenRouter.stub` for `recraft/recraft-v4-styles-pro-vector`."""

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
    model_id='recraft/recraft-v4-styles-pro-vector',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='recraft/recraft-v4-styles-pro-vector',
    modality='text+image->image',
    input_modalities=('text', 'image'),
    output_modalities=('image',),
    context_length=0,
    is_open_weight=False,
    prompt_price_per_m='n/a',
    completion_price_per_m='n/a',
    supported_parameters=('aspect_ratio', 'input_references', 'n', 'output_format'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='recraft-recraft-v4-styles-pro-vector',
    model_id='recraft/recraft-v4-styles-pro-vector',
    name='Recraft: Recraft V4 Styles Pro Vector',
    provider='recraft',
    year=2026,
    spike='vectors',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='recraft/recraft-v4-styles-pro-vector', spike='vectors', endpoint='/api/v1/images/generations', modality='text+image->image', dsm_shards=0>",
    capability_summary='Style-reference-locked pro SVG/vector illustration generation.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/recraft/recraft-v4-styles-pro-vector', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

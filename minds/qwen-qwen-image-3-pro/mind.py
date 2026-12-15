"""Mind formalization and `%OpenRouter.stub` for `qwen/qwen-image-3-pro`."""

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
    model_id='qwen/qwen-image-3-pro',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='qwen/qwen-image-3-pro',
    modality='text+image->image',
    input_modalities=('text', 'image'),
    output_modalities=('image',),
    context_length=0,
    is_open_weight=False,
    prompt_price_per_m='n/a',
    completion_price_per_m='n/a',
    supported_parameters=('aspect_ratio', 'input_references', 'n', 'resolution', 'seed'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='qwen-qwen-image-3-pro',
    model_id='qwen/qwen-image-3-pro',
    name='Qwen: Qwen Image 3 Pro',
    provider='qwen',
    year=2026,
    spike='micro-text',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='qwen/qwen-image-3-pro', spike='micro-text', endpoint='/api/v1/images/generations', modality='text+image->image', dsm_shards=0>",
    capability_summary='High-precision image generation rendering crisp typography down to 10px.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/qwen/qwen-image-3-pro', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

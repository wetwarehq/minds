"""Mind formalization and `%OpenRouter.stub` for `bytedance-seed/seedream-4.5`."""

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
    model_id='bytedance-seed/seedream-4.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='bytedance-seed/seedream-4.5',
    modality='image+text->image',
    input_modalities=('image', 'text'),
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
    slug='bytedance-seed-seedream-4-5',
    model_id='bytedance-seed/seedream-4.5',
    name='ByteDance Seed: Seedream 4.5',
    provider='bytedance-seed',
    year=2025,
    spike='image-gen',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='bytedance-seed/seedream-4.5', spike='image-gen', endpoint='/api/v1/images/generations', modality='image+text->image', dsm_shards=0>",
    capability_summary='Text-to-image and visual editing synthesis (bytedance-seed/seedream-4.5).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/bytedance-seed/seedream-4.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `bytedance-seed/seedream-5-0-flash`."""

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
    model_id='bytedance-seed/seedream-5-0-flash',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='bytedance-seed/seedream-5-0-flash',
    modality='text+image->image',
    input_modalities=('text', 'image'),
    output_modalities=('image',),
    context_length=0,
    is_open_weight=False,
    prompt_price_per_m='n/a',
    completion_price_per_m='n/a',
    supported_parameters=('aspect_ratio', 'background', 'input_references', 'n', 'output_format', 'resolution'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='bytedance-seed-seedream-5-0-flash',
    model_id='bytedance-seed/seedream-5-0-flash',
    name='ByteDance Seed: Seedream 5.0 Flash',
    provider='bytedance-seed',
    year=2026,
    spike='fast-image',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='bytedance-seed/seedream-5-0-flash', spike='fast-image', endpoint='/api/v1/images/generations', modality='text+image->image', dsm_shards=0>",
    capability_summary='High-throughput low-latency image synthesis (bytedance-seed/seedream-5-0-flash).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/bytedance-seed/seedream-5-0-flash', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

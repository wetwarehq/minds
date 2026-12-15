"""Mind formalization and `%OpenRouter.stub` for `tencent/hy-world-2.1-panorama`."""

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
    model_id='tencent/hy-world-2.1-panorama',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='tencent/hy-world-2.1-panorama',
    modality='text->image',
    input_modalities=('text',),
    output_modalities=('image',),
    context_length=0,
    is_open_weight=False,
    prompt_price_per_m='n/a',
    completion_price_per_m='n/a',
    supported_parameters=('n',),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='tencent-hy-world-2-1-panorama',
    model_id='tencent/hy-world-2.1-panorama',
    name='Tencent: HY-World 2.1 Panorama',
    provider='tencent',
    year=2026,
    spike='panoramas',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='tencent/hy-world-2.1-panorama', spike='panoramas', endpoint='/api/v1/images/generations', modality='text->image', dsm_shards=0>",
    capability_summary='Single-prompt 360-degree equirectangular world panorama generator.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/tencent/hy-world-2.1-panorama', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

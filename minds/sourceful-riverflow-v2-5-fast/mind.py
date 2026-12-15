"""Mind formalization and `%OpenRouter.stub` for `sourceful/riverflow-v2.5-fast`."""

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
    model_id='sourceful/riverflow-v2.5-fast',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.IMAGES,
    canonical_slug='sourceful/riverflow-v2.5-fast',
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
    slug='sourceful-riverflow-v2-5-fast',
    model_id='sourceful/riverflow-v2.5-fast',
    name='Sourceful: Riverflow V2.5 Fast',
    provider='sourceful',
    year=2026,
    spike='fast-image',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='sourceful/riverflow-v2.5-fast', spike='fast-image', endpoint='/api/v1/images/generations', modality='text+image->image', dsm_shards=0>",
    capability_summary='High-throughput low-latency image synthesis (sourceful/riverflow-v2.5-fast).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/sourceful/riverflow-v2.5-fast', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

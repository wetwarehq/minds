"""Mind formalization and `%OpenRouter.stub` for `bytedance/seedance-2.5`."""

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
    model_id='bytedance/seedance-2.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='bytedance/seedance-2.5-20260807',
    modality='text->video',
    input_modalities=('text',),
    output_modalities=('video',),
    context_length=0,
    is_open_weight=False,
    prompt_price_per_m='n/a',
    completion_price_per_m='n/a',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='bytedance-seedance-2-5',
    model_id='bytedance/seedance-2.5',
    name='ByteDance: Seedance 2.5',
    provider='bytedance',
    year=2026,
    spike='story-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='bytedance/seedance-2.5', spike='story-video', endpoint='/api/v1/videos', modality='text->video', dsm_shards=0>",
    capability_summary='30-second long-form narrative video with multimodal references, first/last-frame control, and extension.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/bytedance/seedance-2.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

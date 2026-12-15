"""Mind formalization and `%OpenRouter.stub` for `black-forest-labs/flux-video-upscale`."""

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
    model_id='black-forest-labs/flux-video-upscale',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='black-forest-labs/flux-video-upscale-20260819',
    modality='video->video',
    input_modalities=('video',),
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
    slug='black-forest-labs-flux-video-upscale',
    model_id='black-forest-labs/flux-video-upscale',
    name='Black Forest Labs: FLUX Video Upscale',
    provider='black-forest-labs',
    year=2026,
    spike='video-upscale',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='black-forest-labs/flux-video-upscale', spike='video-upscale', endpoint='/api/v1/videos', modality='video->video', dsm_shards=0>",
    capability_summary='Dedicated high-resolution neural video upscaler.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/black-forest-labs/flux-video-upscale', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

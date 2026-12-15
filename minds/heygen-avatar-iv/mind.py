"""Mind formalization and `%OpenRouter.stub` for `heygen/avatar-iv`."""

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
    model_id='heygen/avatar-iv',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='heygen/avatar-iv-20260625',
    modality='image+audio->video',
    input_modalities=('image', 'audio'),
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
    slug='heygen-avatar-iv',
    model_id='heygen/avatar-iv',
    name='HeyGen: Avatar IV',
    provider='heygen',
    year=2026,
    spike='photo-lipsync',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='heygen/avatar-iv', spike='photo-lipsync', endpoint='/api/v1/videos', modality='image+audio->video', dsm_shards=0>",
    capability_summary='Single-photo expressive lip-synced talking-head animation.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/heygen/avatar-iv', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

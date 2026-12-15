"""Mind formalization and `%OpenRouter.stub` for `heygen/heygen-avatar-6-turbo`."""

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
    model_id='heygen/heygen-avatar-6-turbo',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='heygen/heygen-avatar-6-turbo-20261117',
    modality='audio->video',
    input_modalities=('audio',),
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
    slug='heygen-heygen-avatar-6-turbo',
    model_id='heygen/heygen-avatar-6-turbo',
    name='HeyGen: Avatar 6 Turbo',
    provider='heygen',
    year=2026,
    spike='fast-avatars',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='heygen/heygen-avatar-6-turbo', spike='fast-avatars', endpoint='/api/v1/videos', modality='audio->video', dsm_shards=0>",
    capability_summary='Low-latency lip-synced talking avatar video synthesis.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/heygen/heygen-avatar-6-turbo', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

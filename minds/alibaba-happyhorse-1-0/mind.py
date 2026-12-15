"""Mind formalization and `%OpenRouter.stub` for `alibaba/happyhorse-1.0`."""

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
    model_id='alibaba/happyhorse-1.0',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='alibaba/happyhorse-1.0-20260624',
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
    slug='alibaba-happyhorse-1-0',
    model_id='alibaba/happyhorse-1.0',
    name='Alibaba: HappyHorse 1.0',
    provider='alibaba',
    year=2026,
    spike='video-gen',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='alibaba/happyhorse-1.0', spike='video-gen', endpoint='/api/v1/videos', modality='text->video', dsm_shards=0>",
    capability_summary='Text- and image-conditioned video synthesis (alibaba/happyhorse-1.0).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/alibaba/happyhorse-1.0', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

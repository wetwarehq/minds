"""Mind formalization and `%OpenRouter.stub` for `alibaba/happywan-prime`."""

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
    model_id='alibaba/happywan-prime',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='alibaba/happywan-prime-20261207',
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
    slug='alibaba-happywan-prime',
    model_id='alibaba/happywan-prime',
    name='Alibaba: HappyWan Prime',
    provider='alibaba',
    year=2026,
    spike='fast-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='alibaba/happywan-prime', spike='fast-video', endpoint='/api/v1/videos', modality='text->video', dsm_shards=0>",
    capability_summary='Latency- and cost-optimized video generation (alibaba/happywan-prime).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/alibaba/happywan-prime', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

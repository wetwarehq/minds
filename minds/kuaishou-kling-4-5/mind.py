"""Mind formalization and `%OpenRouter.stub` for `kuaishou/kling-4-5`."""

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
    model_id='kuaishou/kling-4-5',
    on_openrouter=False,
    endpoint=OpenRouterEndpoint.NONE,
    canonical_slug='kuaishou/kling-4-5',
    modality='text+image->video',
    input_modalities=('text', 'image'),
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
    slug='kuaishou-kling-4-5',
    model_id='kuaishou/kling-4-5',
    name='Kuaishou: Kling 4.5 (Preview)',
    provider='kuaishou',
    year=2026,
    spike='anime',
    tier=FormalizationTier.SPEC_ONLY,
    formalism="M = <id='kuaishou/kling-4-5', spike='anime', endpoint='NONE', modality='text+image->video', dsm_shards=0>",
    capability_summary='45-second single-pass hand-drawn-timing anime action, smear frames, and impact frames (preview-only; not on OpenRouter as of 2026-12-14).',
    faithfulness_boundary='Off-OpenRouter preview model (marked `?` in FORM as of 2026-12-14); calling OPENROUTER_STUB.build_request() or invoke_live() raises NonExecutableBoundaryError until listed on OpenRouter.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://alphasignal.ai/news/kuaishou-s-kling-4-5-tops-animation-leaderboard-beating-every-rival-by-81-points', 'https://gameslash.app/en/item/kling-4-5-preview-anime-one-image', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

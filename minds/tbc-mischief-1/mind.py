"""Mind formalization and `%OpenRouter.stub` for `tbc/mischief-1`."""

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
    model_id='tbc/mischief-1',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.VIDEOS,
    canonical_slug='tbc/mischief-1-20261023',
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
    slug='tbc-mischief-1',
    model_id='tbc/mischief-1',
    name='TBC: mischief 1',
    provider='tbc',
    year=2026,
    spike='bio-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='tbc/mischief-1', spike='bio-video', endpoint='/api/v1/videos', modality='text+image->video', dsm_shards=0>",
    capability_summary="World's first neuron-derived image-to-video model (5x faster via biological-computing optimization).",
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/tbc/mischief-1', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

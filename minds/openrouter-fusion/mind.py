"""Mind formalization and `%OpenRouter.stub` for `openrouter/fusion`."""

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
    model_id='openrouter/fusion',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openrouter/fusion',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='dynamic',
    completion_price_per_m='dynamic',
    supported_parameters=(),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openrouter-fusion',
    model_id='openrouter/fusion',
    name='OpenRouter: Fusion',
    provider='openrouter',
    year=2026,
    spike='ensemble-fusion',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openrouter/fusion', spike='ensemble-fusion', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Multi-model response fusion across OpenRouter backends.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openrouter/fusion', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

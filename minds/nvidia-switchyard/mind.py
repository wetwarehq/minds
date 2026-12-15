"""Mind formalization and `%OpenRouter.stub` for `nvidia/switchyard`."""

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
    model_id='nvidia/switchyard',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='nvidia/switchyard',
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
    slug='nvidia-switchyard',
    model_id='nvidia/switchyard',
    name='NVIDIA: Switchyard',
    provider='nvidia',
    year=2026,
    spike='cost-router',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='nvidia/switchyard', spike='cost-router', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Open-source market-aware model router optimizing request cost across OpenRouter.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/nvidia/switchyard', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

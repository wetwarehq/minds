"""Mind formalization and `%OpenRouter.stub` for `amazon/nova-pro-v1`."""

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
    model_id='amazon/nova-pro-v1',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='amazon/nova-pro-v1',
    modality='text+image->text',
    input_modalities=('text', 'image'),
    output_modalities=('text',),
    context_length=300000,
    is_open_weight=False,
    prompt_price_per_m='0.80',
    completion_price_per_m='3.20',
    supported_parameters=('max_tokens', 'stop', 'temperature', 'tools', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='amazon-nova-pro-v1',
    model_id='amazon/nova-pro-v1',
    name='Amazon: Nova Pro 1.0',
    provider='amazon',
    year=2024,
    spike='deep-reasoning',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='amazon/nova-pro-v1', spike='deep-reasoning', endpoint='/api/v1/chat/completions', modality='text+image->text', dsm_shards=0>",
    capability_summary='High-compute flagship reasoning for hardest multi-step work.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/amazon/nova-pro-v1', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

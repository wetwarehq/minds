"""Mind formalization and `%OpenRouter.stub` for `aion-labs/aion-rp-llama-3.1-8b`."""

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
    model_id='aion-labs/aion-rp-llama-3.1-8b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='aion-labs/aion-rp-llama-3.1-8b',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=32768,
    is_open_weight=True,
    prompt_price_per_m='0.80',
    completion_price_per_m='1.60',
    supported_parameters=('max_tokens', 'temperature', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='aion-labs-aion-rp-llama-3-1-8b',
    model_id='aion-labs/aion-rp-llama-3.1-8b',
    name='AionLabs: Aion-RP 1.0 (8B)',
    provider='aion-labs',
    year=2025,
    spike='roleplay',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='aion-labs/aion-rp-llama-3.1-8b', spike='roleplay', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Creative fiction, character consistency, and storytelling.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/aion-labs/aion-rp-llama-3.1-8b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

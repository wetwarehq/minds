"""Mind formalization and `%OpenRouter.stub` for `perceptron/perceptron-mk1`."""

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
    model_id='perceptron/perceptron-mk1',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='perceptron/perceptron-mk1-20260512',
    modality='text+image+video->text',
    input_modalities=('text', 'image', 'video'),
    output_modalities=('text',),
    context_length=32768,
    is_open_weight=False,
    prompt_price_per_m='0.15',
    completion_price_per_m='1.50',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'presence_penalty', 'reasoning', 'structured_outputs', 'temperature', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='perceptron-perceptron-mk1',
    model_id='perceptron/perceptron-mk1',
    name='Perceptron: Perceptron Mk1',
    provider='perceptron',
    year=2026,
    spike='spatial-boxes',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='perceptron/perceptron-mk1', spike='spatial-boxes', endpoint='/api/v1/chat/completions', modality='text+image+video->text', dsm_shards=0>",
    capability_summary='Embodied visual grounding with structured spatial annotations.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/perceptron/perceptron-mk1', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

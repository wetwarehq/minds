"""Mind formalization and `%OpenRouter.stub` for `perceptron/perceptron-mk1.5`."""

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
    model_id='perceptron/perceptron-mk1.5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='perceptron/perceptron-mk1.5-20260925',
    modality='text+image+audio+video->text',
    input_modalities=('text', 'image', 'video', 'audio'),
    output_modalities=('text',),
    context_length=36864,
    is_open_weight=False,
    prompt_price_per_m='0.15',
    completion_price_per_m='1.50',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'presence_penalty', 'reasoning', 'reasoning_effort', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='perceptron-perceptron-mk1-5',
    model_id='perceptron/perceptron-mk1.5',
    name='Perceptron: Perceptron Mk1.5',
    provider='perceptron',
    year=2026,
    spike='embodied',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='perceptron/perceptron-mk1.5', spike='embodied', endpoint='/api/v1/chat/completions', modality='text+image+audio+video->text', dsm_shards=0>",
    capability_summary='Physical-agent reasoning over text, image, video, and audio outputting structured points, boxes, polygons, and tracks.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/perceptron/perceptron-mk1.5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `openrouter/auto-beta`."""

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
    model_id='openrouter/auto-beta',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openrouter/auto-beta',
    modality='text+image+file+audio+video->text+image',
    input_modalities=('text', 'image', 'audio', 'file', 'video'),
    output_modalities=('text', 'image'),
    context_length=2000000,
    is_open_weight=False,
    prompt_price_per_m='dynamic',
    completion_price_per_m='dynamic',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'strict_tool_schemas', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p', 'verbosity'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openrouter-auto-beta',
    model_id='openrouter/auto-beta',
    name='Auto Router (Beta)',
    provider='openrouter',
    year=2026,
    spike='image-gen',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openrouter/auto-beta', spike='image-gen', endpoint='/api/v1/chat/completions', modality='text+image+file+audio+video->text+image', dsm_shards=0>",
    capability_summary='Text-to-image and visual editing synthesis (openrouter/auto-beta).',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openrouter/auto-beta', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

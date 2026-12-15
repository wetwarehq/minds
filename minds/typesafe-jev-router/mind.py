"""Mind formalization and `%OpenRouter.stub` for `typesafe/jev-router`."""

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
    model_id='typesafe/jev-router',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='typesafe/jev-router',
    modality='text+image+file+audio+video->text',
    input_modalities=('audio', 'file', 'image', 'text', 'video'),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='dynamic',
    completion_price_per_m='dynamic',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'strict_tool_schemas', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p', 'verbosity'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='typesafe-jev-router',
    model_id='typesafe/jev-router',
    name='TypeSafe: Jev Router',
    provider='typesafe',
    year=2026,
    spike='effort-router',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='typesafe/jev-router', spike='effort-router', endpoint='/api/v1/chat/completions', modality='text+image+file+audio+video->text', dsm_shards=0>",
    capability_summary='System-One adaptive router selecting both target model and reasoning effort per request.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/typesafe/jev-router', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `google/gemma-4-26b-a4b-it`."""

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
    model_id='google/gemma-4-26b-a4b-it',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemma-4-26b-a4b-it-20260403',
    modality='text+image+video->text',
    input_modalities=('image', 'text', 'video'),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=True,
    prompt_price_per_m='0.08',
    completion_price_per_m='0.23',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('google/gemma-4-26b-a4b-it:free', 'google/gemma-4-26b-a4b-it:tee'),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemma-4-26b-a4b-it',
    model_id='google/gemma-4-26b-a4b-it',
    name='Google: Gemma 4 26B A4B',
    provider='google',
    year=2026,
    spike='edge-open',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemma-4-26b-a4b-it', spike='edge-open', endpoint='/api/v1/chat/completions', modality='text+image+video->text', dsm_shards=0>",
    capability_summary='Compact open-weight model suited for local/edge inference.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemma-4-26b-a4b-it', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

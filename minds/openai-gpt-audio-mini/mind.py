"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-audio-mini`."""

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
    model_id='openai/gpt-audio-mini',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-audio-mini',
    modality='text+audio->text+audio',
    input_modalities=('text', 'audio'),
    output_modalities=('text', 'audio'),
    context_length=128000,
    is_open_weight=False,
    prompt_price_per_m='0.60',
    completion_price_per_m='2.40',
    supported_parameters=('frequency_penalty', 'logit_bias', 'logprobs', 'max_tokens', 'presence_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-audio-mini',
    model_id='openai/gpt-audio-mini',
    name='OpenAI: GPT Audio Mini',
    provider='openai',
    year=2026,
    spike='voice-mini',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-audio-mini', spike='voice-mini', endpoint='/api/v1/chat/completions', modality='text+audio->text+audio', dsm_shards=0>",
    capability_summary='Low-latency, low-cost native speech-to-speech audio interaction.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-audio-mini', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

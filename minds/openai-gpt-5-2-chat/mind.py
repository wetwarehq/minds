"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-5.2-chat`."""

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
    model_id='openai/gpt-5.2-chat',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-5.2-chat-20251211',
    modality='text+image+file->text',
    input_modalities=('file', 'image', 'text'),
    output_modalities=('text',),
    context_length=128000,
    is_open_weight=False,
    prompt_price_per_m='1.75',
    completion_price_per_m='14.00',
    supported_parameters=('max_completion_tokens', 'response_format', 'seed', 'structured_outputs', 'tool_choice', 'tools', 'verbosity'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-5-2-chat',
    model_id='openai/gpt-5.2-chat',
    name='OpenAI: GPT-5.2 Chat',
    provider='openai',
    year=2025,
    spike='multimodal-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-5.2-chat', spike='multimodal-agent', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Multimodal instruction-following and tool-calling agent.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-5.2-chat', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

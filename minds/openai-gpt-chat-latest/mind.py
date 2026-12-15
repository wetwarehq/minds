"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-chat-latest`."""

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
    model_id='openai/gpt-chat-latest',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-chat-latest-20260505',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=400000,
    is_open_weight=False,
    prompt_price_per_m='5.00',
    completion_price_per_m='30.00',
    supported_parameters=('max_tokens', 'response_format', 'seed', 'structured_outputs', 'tool_choice', 'tools'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-chat-latest',
    model_id='openai/gpt-chat-latest',
    name='OpenAI: GPT Chat Latest',
    provider='openai',
    year=2026,
    spike='multimodal-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-chat-latest', spike='multimodal-agent', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Multimodal instruction-following and tool-calling agent.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-chat-latest', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `qwen/qwen3.8-omni-flash`."""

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
    model_id='qwen/qwen3.8-omni-flash',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='qwen/qwen3.8-omni-flash-20260918',
    modality='text+image+audio+video->text',
    input_modalities=('text', 'image', 'audio', 'video'),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='0.15',
    completion_price_per_m='0.47',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_tokens', 'presence_penalty', 'reasoning', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='qwen-qwen3-8-omni-flash',
    model_id='qwen/qwen3.8-omni-flash',
    name='Qwen: Qwen3.8 Omni Flash',
    provider='qwen',
    year=2026,
    spike='av-agents',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='qwen/qwen3.8-omni-flash', spike='av-agents', endpoint='/api/v1/chat/completions', modality='text+image+audio+video->text', dsm_shards=0>",
    capability_summary='Native omni-modal audio-video agentic reasoning and summarization.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/qwen/qwen3.8-omni-flash', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

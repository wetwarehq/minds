"""Mind formalization and `%OpenRouter.stub` for `qwen/qwen3.8-27b`."""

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
    model_id='qwen/qwen3.8-27b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='qwen/qwen3.8-27b-20260814',
    modality='text+image+video->text',
    input_modalities=('text', 'image', 'video'),
    output_modalities=('text',),
    context_length=1024000,
    is_open_weight=True,
    prompt_price_per_m='0.04',
    completion_price_per_m='1.50',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'strict_tool_schemas', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_a', 'top_k', 'top_logprobs', 'top_p'),
    variants=('qwen/qwen3.8-27b:batch', 'qwen/qwen3.8-27b:tee'),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='qwen-qwen3-8-27b',
    model_id='qwen/qwen3.8-27b',
    name='Qwen: Qwen3.8 27B',
    provider='qwen',
    year=2026,
    spike='dense-vl',
    tier=FormalizationTier.EXECUTABLE,
    formalism="M = <id='qwen/qwen3.8-27b', spike='dense-vl', endpoint='/api/v1/chat/completions', modality='text+image+video->text', dsm_shards=2>",
    capability_summary='Empirically DSM-VI-AI sharded (native + exogenous prompt) open-weight 27B dense vision-language model.',
    faithfulness_boundary='Empirically polygraphed via committed DSM-VI-AI shards (exact SHA-256 contentHash and clinical invariants verified offline) plus offline-validated OpenRouter request stub; live inference remains bounded by OPENROUTER_API_KEY and remote weights.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=('dsm6ai:qwen-qwen3-8-27b', 'dsm6ai:qwen-qwen3-8-27b-sp-fabc5c9f'),
    references=('https://openrouter.ai/qwen/qwen3.8-27b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

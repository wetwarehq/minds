"""Mind formalization and `%OpenRouter.stub` for `qwen/qwen4-35b-a3b`."""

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
    model_id='qwen/qwen4-35b-a3b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='qwen/qwen4-35b-a3b-20261203',
    modality='text+image+video->text',
    input_modalities=('text', 'image', 'video'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='0.02',
    completion_price_per_m='0.14',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('qwen/qwen4-35b-a3b:tee',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='qwen-qwen4-35b-a3b',
    model_id='qwen/qwen4-35b-a3b',
    name='Qwen: Qwen4 35B A3B',
    provider='qwen',
    year=2026,
    spike='open-sparse',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='qwen/qwen4-35b-a3b', spike='open-sparse', endpoint='/api/v1/chat/completions', modality='text+image+video->text', dsm_shards=0>",
    capability_summary='Open-weight 35B/3B-active multimodal MoE sharing the Qwen4 Max architecture.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/qwen/qwen4-35b-a3b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

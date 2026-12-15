"""Mind formalization and `%OpenRouter.stub` for `qwen/qwen3.8-max-0902`."""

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
    model_id='qwen/qwen3.8-max-0902',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='qwen/qwen3.8-max-20260902',
    modality='text+image+video->text',
    input_modalities=('text', 'image', 'video'),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='2.00',
    completion_price_per_m='6.00',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_tokens', 'presence_penalty', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('qwen/qwen3.8-max-0902:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='qwen-qwen3-8-max-0902',
    model_id='qwen/qwen3.8-max-0902',
    name='Qwen: Qwen3.8 Max (0902)',
    provider='qwen',
    year=2026,
    spike='long-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='qwen/qwen3.8-max-0902', spike='long-video', endpoint='/api/v1/chat/completions', modality='text+image+video->text', dsm_shards=0>",
    capability_summary='Long-context native video and multimodal reasoning.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/qwen/qwen3.8-max-0902', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

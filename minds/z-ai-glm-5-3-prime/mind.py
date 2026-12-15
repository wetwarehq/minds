"""Mind formalization and `%OpenRouter.stub` for `z-ai/glm-5.3-prime`."""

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
    model_id='z-ai/glm-5.3-prime',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='z-ai/glm-5.3-prime-20260921',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='1.68',
    completion_price_per_m='5.28',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_tokens', 'presence_penalty', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'stop', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='z-ai-glm-5-3-prime',
    model_id='z-ai/glm-5.3-prime',
    name='Z.ai: GLM 5.3 Prime',
    provider='z-ai',
    year=2026,
    spike='fast-1m',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='z-ai/glm-5.3-prime', spike='fast-1m', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Inference-accelerated 1M-context GLM-5.3 delivering 1.5-2x throughput.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/z-ai/glm-5.3-prime', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

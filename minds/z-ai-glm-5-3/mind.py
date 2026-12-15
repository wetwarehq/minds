"""Mind formalization and `%OpenRouter.stub` for `z-ai/glm-5.3`."""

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
    model_id='z-ai/glm-5.3',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='z-ai/glm-5.3-20260816',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='0.07',
    completion_price_per_m='1.40',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'strict_tool_schemas', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('z-ai/glm-5.3:batch', 'z-ai/glm-5.3:free'),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='z-ai-glm-5-3',
    model_id='z-ai/glm-5.3',
    name='Z.ai: GLM 5.3',
    provider='z-ai',
    year=2026,
    spike='open-dense',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='z-ai/glm-5.3', spike='open-dense', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Open-weight self-hostable general instruction and reasoning model.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/z-ai/glm-5.3', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

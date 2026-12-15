"""Mind formalization and `%OpenRouter.stub` for `nvidia/nemotron-3-ultra-550b-a55b`."""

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
    model_id='nvidia/nemotron-3-ultra-550b-a55b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='nvidia/nemotron-3-ultra-550b-a55b-20260604',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=True,
    prompt_price_per_m='0.30',
    completion_price_per_m='1.20',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('nvidia/nemotron-3-ultra-550b-a55b:free',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='nvidia-nemotron-3-ultra-550b-a55b',
    model_id='nvidia/nemotron-3-ultra-550b-a55b',
    name='NVIDIA: Nemotron 3 Ultra',
    provider='nvidia',
    year=2026,
    spike='open-flagship',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='nvidia/nemotron-3-ultra-550b-a55b', spike='open-flagship', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Frontier-scale open-weight reasoning and agentic engineering.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/nvidia/nemotron-3-ultra-550b-a55b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

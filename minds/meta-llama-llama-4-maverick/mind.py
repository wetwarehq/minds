"""Mind formalization and `%OpenRouter.stub` for `meta-llama/llama-4-maverick`."""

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
    model_id='meta-llama/llama-4-maverick',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='meta-llama/llama-4-maverick-17b-128e-instruct',
    modality='text+image->text',
    input_modalities=('text', 'image'),
    output_modalities=('text',),
    context_length=524288,
    is_open_weight=True,
    prompt_price_per_m='0.35',
    completion_price_per_m='1.00',
    supported_parameters=('frequency_penalty', 'logit_bias', 'logprobs', 'max_tokens', 'presence_penalty', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='meta-llama-llama-4-maverick',
    model_id='meta-llama/llama-4-maverick',
    name='Meta: Llama 4 Maverick',
    provider='meta-llama',
    year=2025,
    spike='sparse-moe',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='meta-llama/llama-4-maverick', spike='sparse-moe', endpoint='/api/v1/chat/completions', modality='text+image->text', dsm_shards=0>",
    capability_summary='Open-weight sparse Mixture-of-Experts balancing capacity and active FLOPs.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/meta-llama/llama-4-maverick', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

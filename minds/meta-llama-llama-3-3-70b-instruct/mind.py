"""Mind formalization and `%OpenRouter.stub` for `meta-llama/llama-3.3-70b-instruct`."""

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
    model_id='meta-llama/llama-3.3-70b-instruct',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='meta-llama/llama-3.3-70b-instruct',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=131072,
    is_open_weight=True,
    prompt_price_per_m='0.59',
    completion_price_per_m='0.79',
    supported_parameters=('frequency_penalty', 'logit_bias', 'logprobs', 'max_tokens', 'min_p', 'presence_penalty', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='meta-llama-llama-3-3-70b-instruct',
    model_id='meta-llama/llama-3.3-70b-instruct',
    name='Meta: Llama 3.3 70B Instruct',
    provider='meta-llama',
    year=2024,
    spike='open-dense',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='meta-llama/llama-3.3-70b-instruct', spike='open-dense', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Open-weight self-hostable general instruction and reasoning model.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/meta-llama/llama-3.3-70b-instruct', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

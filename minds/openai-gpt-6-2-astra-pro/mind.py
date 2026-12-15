"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-6.2-astra-pro`."""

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
    model_id='openai/gpt-6.2-astra-pro',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-6.2-astra-pro-20261117',
    modality='text+image+file->text',
    input_modalities=('file', 'image', 'text'),
    output_modalities=('text',),
    context_length=1050000,
    is_open_weight=False,
    prompt_price_per_m='8.00',
    completion_price_per_m='40.00',
    supported_parameters=('include_reasoning', 'max_completion_tokens', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'structured_outputs', 'tool_choice', 'tools', 'verbosity'),
    variants=('openai/gpt-6.2-astra-pro:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-6-2-astra-pro',
    model_id='openai/gpt-6.2-astra-pro',
    name='OpenAI: GPT-6.2 Astra Pro',
    provider='openai',
    year=2026,
    spike='deep-engineering',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-6.2-astra-pro', spike='deep-engineering', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Pro-mode extended reasoning tier of GPT-6.2 Astra for hardest scientific and engineering tasks.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-6.2-astra-pro', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `mistralai/mistral-medium-3-5`."""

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
    model_id='mistralai/mistral-medium-3-5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='mistralai/mistral-medium-3.5-20260430',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=True,
    prompt_price_per_m='1.50',
    completion_price_per_m='7.50',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'presence_penalty', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=('mistralai/mistral-medium-3-5:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='mistralai-mistral-medium-3-5',
    model_id='mistralai/mistral-medium-3-5',
    name='Mistral: Mistral Medium 3.5',
    provider='mistralai',
    year=2026,
    spike='daily-driver',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='mistralai/mistral-medium-3-5', spike='daily-driver', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Balanced frontier quality and latency for everyday engineering.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/mistralai/mistral-medium-3-5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

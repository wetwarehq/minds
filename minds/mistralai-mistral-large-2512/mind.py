"""Mind formalization and `%OpenRouter.stub` for `mistralai/mistral-large-2512`."""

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
    model_id='mistralai/mistral-large-2512',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='mistralai/mistral-large-2512',
    modality='text+image+file->text',
    input_modalities=('text', 'image', 'file'),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=True,
    prompt_price_per_m='0.50',
    completion_price_per_m='1.50',
    supported_parameters=('frequency_penalty', 'max_tokens', 'presence_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=('mistralai/mistral-large-2512:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='mistralai-mistral-large-2512',
    model_id='mistralai/mistral-large-2512',
    name='Mistral: Mistral Large 3 2512',
    provider='mistralai',
    year=2025,
    spike='open-dense',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='mistralai/mistral-large-2512', spike='open-dense', endpoint='/api/v1/chat/completions', modality='text+image+file->text', dsm_shards=0>",
    capability_summary='Open-weight self-hostable general instruction and reasoning model.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/mistralai/mistral-large-2512', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

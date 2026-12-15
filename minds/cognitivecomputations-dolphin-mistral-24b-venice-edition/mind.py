"""Mind formalization and `%OpenRouter.stub` for `cognitivecomputations/dolphin-mistral-24b-venice-edition`."""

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
    model_id='cognitivecomputations/dolphin-mistral-24b-venice-edition',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='venice/uncensored',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=128000,
    is_open_weight=True,
    prompt_price_per_m='0.20',
    completion_price_per_m='0.90',
    supported_parameters=('frequency_penalty', 'max_tokens', 'presence_penalty', 'response_format', 'stop', 'temperature', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='cognitivecomputations-dolphin-mistral-24b-venice-edition',
    model_id='cognitivecomputations/dolphin-mistral-24b-venice-edition',
    name='Venice: Uncensored',
    provider='cognitivecomputations',
    year=2025,
    spike='uncensored-24b',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='cognitivecomputations/dolphin-mistral-24b-venice-edition', spike='uncensored-24b', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Uncensored 24B instruction-following Mistral derivative.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/cognitivecomputations/dolphin-mistral-24b-venice-edition', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

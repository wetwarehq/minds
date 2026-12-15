"""Mind formalization and `%OpenRouter.stub` for `perplexity/sonar-deep-research`."""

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
    model_id='perplexity/sonar-deep-research',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='perplexity/sonar-deep-research',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=128000,
    is_open_weight=False,
    prompt_price_per_m='2.00',
    completion_price_per_m='8.00',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'presence_penalty', 'reasoning', 'temperature', 'top_k', 'top_p', 'web_search_options'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='perplexity-sonar-deep-research',
    model_id='perplexity/sonar-deep-research',
    name='Perplexity: Sonar Deep Research',
    provider='perplexity',
    year=2025,
    spike='deep-web',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='perplexity/sonar-deep-research', spike='deep-web', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Exhaustive multi-step autonomous web research reporting.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/perplexity/sonar-deep-research', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

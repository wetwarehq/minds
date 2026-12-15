"""Mind formalization and `%OpenRouter.stub` for `relace/relace-search`."""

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
    model_id='relace/relace-search',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='relace/relace-search-20251208',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=256000,
    is_open_weight=False,
    prompt_price_per_m='1.00',
    completion_price_per_m='3.00',
    supported_parameters=('max_tokens', 'response_format', 'seed', 'stop', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='relace-relace-search',
    model_id='relace/relace-search',
    name='Relace: Relace Search',
    provider='relace',
    year=2025,
    spike='repo-grep',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='relace/relace-search', spike='repo-grep', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Agentic codebase discovery firing 4-12 parallel view_file and grep tool calls instead of static RAG.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/relace/relace-search', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

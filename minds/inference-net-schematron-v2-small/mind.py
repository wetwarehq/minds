"""Mind formalization and `%OpenRouter.stub` for `inference-net/schematron-v2-small`."""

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
    model_id='inference-net/schematron-v2-small',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='inference-net/schematron-v2-small-20260902',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=128000,
    is_open_weight=True,
    prompt_price_per_m='0.05',
    completion_price_per_m='0.23',
    supported_parameters=('frequency_penalty', 'logit_bias', 'max_tokens', 'min_p', 'presence_penalty', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='inference-net-schematron-v2-small',
    model_id='inference-net/schematron-v2-small',
    name='Inference.net: Schematron V2 Small',
    provider='inference-net',
    year=2026,
    spike='schema-extract',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='inference-net/schematron-v2-small', spike='schema-extract', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Compact schema-enforced HTML-to-JSON extraction specialist.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/inference-net/schematron-v2-small', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

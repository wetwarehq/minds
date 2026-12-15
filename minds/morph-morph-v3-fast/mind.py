"""Mind formalization and `%OpenRouter.stub` for `morph/morph-v3-fast`."""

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
    model_id='morph/morph-v3-fast',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='morph/morph-v3-fast',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=False,
    prompt_price_per_m='0.80',
    completion_price_per_m='1.20',
    supported_parameters=('logprobs', 'max_tokens', 'response_format', 'stop', 'structured_outputs', 'temperature', 'top_logprobs'),
    variants=('morph/morph-v3-fast:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='morph-morph-v3-fast',
    model_id='morph/morph-v3-fast',
    name='Morph: Morph V3 Fast',
    provider='morph',
    year=2025,
    spike='fast-apply',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='morph/morph-v3-fast', spike='fast-apply', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Ultra-low-latency code patch merging for interactive IDE loops.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/morph/morph-v3-fast', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

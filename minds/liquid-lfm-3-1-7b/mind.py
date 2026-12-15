"""Mind formalization and `%OpenRouter.stub` for `liquid/lfm-3-1.7b`."""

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
    model_id='liquid/lfm-3-1.7b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='liquid/lfm-3-1.7b-20261106',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=True,
    prompt_price_per_m='0.08',
    completion_price_per_m='0.20',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_completion_tokens', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('liquid/lfm-3-1.7b:free',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='liquid-lfm-3-1-7b',
    model_id='liquid/lfm-3-1.7b',
    name='LiquidAI: LFM3-1.7B',
    provider='liquid',
    year=2026,
    spike='edge-256k',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='liquid/lfm-3-1.7b', spike='edge-256k', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Compact 1.7B reasoning tool-caller with a 256K-token context window.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/liquid/lfm-3-1.7b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

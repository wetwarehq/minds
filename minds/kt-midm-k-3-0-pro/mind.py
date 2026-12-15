"""Mind formalization and `%OpenRouter.stub` for `kt/midm-k-3.0-pro`."""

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
    model_id='kt/midm-k-3.0-pro',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='kt/midm-k-3.0-pro',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=261795,
    is_open_weight=False,
    prompt_price_per_m='0.20',
    completion_price_per_m='0.80',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_tokens', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='kt-midm-k-3-0-pro',
    model_id='kt/midm-k-3.0-pro',
    name='KT: Mi:dm K 3.0 Pro',
    provider='kt',
    year=2026,
    spike='mamba-hybrid',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='kt/midm-k-3.0-pro', spike='mamba-hybrid', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='120B/12B-active hybrid Mamba + MoE + attention Korean/multilingual reasoner.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/kt/midm-k-3.0-pro', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

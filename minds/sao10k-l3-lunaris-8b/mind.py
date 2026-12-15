"""Mind formalization and `%OpenRouter.stub` for `sao10k/l3-lunaris-8b`."""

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
    model_id='sao10k/l3-lunaris-8b',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='sao10k/l3-lunaris-8b',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=8192,
    is_open_weight=True,
    prompt_price_per_m='0.04',
    completion_price_per_m='0.05',
    supported_parameters=('frequency_penalty', 'logit_bias', 'logprobs', 'max_tokens', 'presence_penalty', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='sao10k-l3-lunaris-8b',
    model_id='sao10k/l3-lunaris-8b',
    name='Sao10K: Llama 3 8B Lunaris',
    provider='sao10k',
    year=2024,
    spike='roleplay',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='sao10k/l3-lunaris-8b', spike='roleplay', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Creative fiction, character consistency, and storytelling.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/sao10k/l3-lunaris-8b', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

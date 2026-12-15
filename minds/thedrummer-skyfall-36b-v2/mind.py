"""Mind formalization and `%OpenRouter.stub` for `thedrummer/skyfall-36b-v2`."""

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
    model_id='thedrummer/skyfall-36b-v2',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='thedrummer/skyfall-36b-v2',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=32768,
    is_open_weight=True,
    prompt_price_per_m='0.55',
    completion_price_per_m='0.80',
    supported_parameters=('frequency_penalty', 'logit_bias', 'logprobs', 'max_tokens', 'presence_penalty', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='thedrummer-skyfall-36b-v2',
    model_id='thedrummer/skyfall-36b-v2',
    name='TheDrummer: Skyfall 36B V2',
    provider='thedrummer',
    year=2025,
    spike='roleplay',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='thedrummer/skyfall-36b-v2', spike='roleplay', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Creative fiction, character consistency, and storytelling.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/thedrummer/skyfall-36b-v2', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

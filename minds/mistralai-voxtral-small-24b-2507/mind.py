"""Mind formalization and `%OpenRouter.stub` for `mistralai/voxtral-small-24b-2507`."""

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
    model_id='mistralai/voxtral-small-24b-2507',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='mistralai/voxtral-small-24b-2507',
    modality='text+file+audio->text',
    input_modalities=('text', 'audio', 'file'),
    output_modalities=('text',),
    context_length=32768,
    is_open_weight=True,
    prompt_price_per_m='0.10',
    completion_price_per_m='0.30',
    supported_parameters=('frequency_penalty', 'max_tokens', 'presence_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='mistralai-voxtral-small-24b-2507',
    model_id='mistralai/voxtral-small-24b-2507',
    name='Mistral: Voxtral Small 24B 2507',
    provider='mistralai',
    year=2025,
    spike='audio-24b',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='mistralai/voxtral-small-24b-2507', spike='audio-24b', endpoint='/api/v1/chat/completions', modality='text+file+audio->text', dsm_shards=0>",
    capability_summary='24B native audio understanding and spoken-input instruction model.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/mistralai/voxtral-small-24b-2507', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

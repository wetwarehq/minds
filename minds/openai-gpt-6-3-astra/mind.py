"""Mind formalization and `%OpenRouter.stub` for `openai/gpt-6.3-astra`."""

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
    model_id='openai/gpt-6.3-astra',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='openai/gpt-6.3-astra-20261211',
    modality='text+image+file+audio->text',
    input_modalities=('file', 'image', 'text', 'audio'),
    output_modalities=('text',),
    context_length=1050000,
    is_open_weight=False,
    prompt_price_per_m='8.00',
    completion_price_per_m='40.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'structured_outputs', 'tool_choice', 'tools', 'verbosity'),
    variants=('openai/gpt-6.3-astra:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='openai-gpt-6-3-astra',
    model_id='openai/gpt-6.3-astra',
    name='OpenAI: GPT-6.3 Astra',
    provider='openai',
    year=2026,
    spike='worlds',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='openai/gpt-6.3-astra', spike='worlds', endpoint='/api/v1/chat/completions', modality='text+image+file+audio->text', dsm_shards=0>",
    capability_summary='One-shot interactive 3D browser worlds, physics sandboxes, playable games, and physical engineering with persistent reasoning and native audio/video understanding.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/openai/gpt-6.3-astra', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

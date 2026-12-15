"""Mind formalization and `%OpenRouter.stub` for `google/gemini-4-carbon`."""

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
    model_id='google/gemini-4-carbon',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-4-carbon-20261110',
    modality='text+image+file+audio+video->text',
    input_modalities=('audio', 'file', 'image', 'text', 'video'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='4.00',
    completion_price_per_m='20.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=('google/gemini-4-carbon:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-4-carbon',
    model_id='google/gemini-4-carbon',
    name='Google: Gemini 4 Carbon',
    provider='google',
    year=2026,
    spike='science',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-4-carbon', spike='science', endpoint='/api/v1/chat/completions', modality='text+image+file+audio+video->text', dsm_shards=0>",
    capability_summary='Deepest Google frontier reasoning across scientific research, multimodal Office/OpenDocument analysis, and long decode.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-4-carbon', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

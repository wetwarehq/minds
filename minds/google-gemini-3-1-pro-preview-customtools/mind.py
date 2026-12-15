"""Mind formalization and `%OpenRouter.stub` for `google/gemini-3.1-pro-preview-customtools`."""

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
    model_id='google/gemini-3.1-pro-preview-customtools',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/gemini-3.1-pro-preview-customtools-20260219',
    modality='text+image+file+audio+video->text',
    input_modalities=('text', 'audio', 'image', 'video', 'file'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='2.00',
    completion_price_per_m='12.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'seed', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-gemini-3-1-pro-preview-customtools',
    model_id='google/gemini-3.1-pro-preview-customtools',
    name='Google: Gemini 3.1 Pro Preview Custom Tools',
    provider='google',
    year=2026,
    spike='long-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/gemini-3.1-pro-preview-customtools', spike='long-video', endpoint='/api/v1/chat/completions', modality='text+image+file+audio+video->text', dsm_shards=0>",
    capability_summary='Long-context native video and multimodal reasoning.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/gemini-3.1-pro-preview-customtools', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

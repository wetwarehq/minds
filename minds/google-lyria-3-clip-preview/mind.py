"""Mind formalization and `%OpenRouter.stub` for `google/lyria-3-clip-preview`."""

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
    model_id='google/lyria-3-clip-preview',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='google/lyria-3-clip-preview-20260330',
    modality='text+image->text+audio',
    input_modalities=('text', 'image'),
    output_modalities=('text', 'audio'),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='0.00',
    completion_price_per_m='0.00',
    supported_parameters=('max_tokens', 'response_format', 'seed', 'temperature', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='google-lyria-3-clip-preview',
    model_id='google/lyria-3-clip-preview',
    name='Google: Lyria 3 Clip Preview',
    provider='google',
    year=2026,
    spike='music-clips',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='google/lyria-3-clip-preview', spike='music-clips', endpoint='/api/v1/chat/completions', modality='text+image->text+audio', dsm_shards=0>",
    capability_summary='Short-form 48kHz musical cue and clip synthesis from text or image prompts.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/google/lyria-3-clip-preview', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

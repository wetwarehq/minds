"""Mind formalization and `%OpenRouter.stub` for `xiaomi/mimo-v2.6-flash-mopd`."""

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
    model_id='xiaomi/mimo-v2.6-flash-mopd',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='xiaomi/mimo-v2.6-flash-mopd-20260927',
    modality='text+image+audio+video->text',
    input_modalities=('text', 'image', 'video', 'audio'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='0.50',
    completion_price_per_m='1.00',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='xiaomi-mimo-v2-6-flash-mopd',
    model_id='xiaomi/mimo-v2.6-flash-mopd',
    name='Xiaomi: MiMo-V2.6-Flash-MOPD',
    provider='xiaomi',
    year=2026,
    spike='multi-teacher',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='xiaomi/mimo-v2.6-flash-mopd', spike='multi-teacher', endpoint='/api/v1/chat/completions', modality='text+image+audio+video->text', dsm_shards=0>",
    capability_summary='309B/15B-active 1M-context multimodal MoE distilled via multi-teacher MOPD.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/xiaomi/mimo-v2.6-flash-mopd', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

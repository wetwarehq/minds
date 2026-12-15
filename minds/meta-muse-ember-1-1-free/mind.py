"""Mind formalization and `%OpenRouter.stub` for `meta/muse-ember-1.1:free`."""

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
    model_id='meta/muse-ember-1.1:free',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='meta/muse-ember-1.1-20261208',
    modality='text+image+file+audio+video->text',
    input_modalities=('text', 'image', 'video', 'file', 'audio'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='0.00',
    completion_price_per_m='0.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='meta-muse-ember-1-1-free',
    model_id='meta/muse-ember-1.1:free',
    name='Meta: Muse Ember 1.1 (free)',
    provider='meta',
    year=2026,
    spike='free-subagents',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='meta/muse-ember-1.1:free', spike='free-subagents', endpoint='/api/v1/chat/completions', modality='text+image+file+audio+video->text', dsm_shards=0>",
    capability_summary='Zero-cost lightweight execution model for high-volume agent subtasks.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/meta/muse-ember-1.1:free', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

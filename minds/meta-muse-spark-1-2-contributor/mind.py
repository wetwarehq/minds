"""Mind formalization and `%OpenRouter.stub` for `meta/muse-spark-1.2-contributor`."""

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
    model_id='meta/muse-spark-1.2-contributor',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='meta/muse-spark-1.2-contributor-20260805',
    modality='text+image+file+video->text',
    input_modalities=('text', 'image', 'video', 'file'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=False,
    prompt_price_per_m='0.10',
    completion_price_per_m='0.20',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='meta-muse-spark-1-2-contributor',
    model_id='meta/muse-spark-1.2-contributor',
    name='Meta: Muse Spark 1.2 Contributor',
    provider='meta',
    year=2026,
    spike='long-video',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='meta/muse-spark-1.2-contributor', spike='long-video', endpoint='/api/v1/chat/completions', modality='text+image+file+video->text', dsm_shards=0>",
    capability_summary='Long-context native video and multimodal reasoning.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/meta/muse-spark-1.2-contributor', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

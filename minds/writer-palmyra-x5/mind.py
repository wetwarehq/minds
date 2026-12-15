"""Mind formalization and `%OpenRouter.stub` for `writer/palmyra-x5`."""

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
    model_id='writer/palmyra-x5',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='writer/palmyra-x5-20250428',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1040000,
    is_open_weight=False,
    prompt_price_per_m='0.60',
    completion_price_per_m='6.00',
    supported_parameters=('max_tokens', 'stop', 'temperature', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='writer-palmyra-x5',
    model_id='writer/palmyra-x5',
    name='Writer: Palmyra X5',
    provider='writer',
    year=2026,
    spike='general-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='writer/palmyra-x5', spike='general-agent', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Multimodal instruction-following and tool-calling agent.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/writer/palmyra-x5', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

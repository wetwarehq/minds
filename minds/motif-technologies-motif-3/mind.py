"""Mind formalization and `%OpenRouter.stub` for `motif-technologies/motif-3`."""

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
    model_id='motif-technologies/motif-3',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='motif-technologies/motif-3',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=262144,
    is_open_weight=True,
    prompt_price_per_m='0.30',
    completion_price_per_m='1.20',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logprobs', 'max_tokens', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='motif-technologies-motif-3',
    model_id='motif-technologies/motif-3',
    name='Motif Technologies: Motif 3',
    provider='motif-technologies',
    year=2026,
    spike='korean-moe',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='motif-technologies/motif-3', spike='korean-moe', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='314B/13.2B-active English/Korean multilingual MoE.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/motif-technologies/motif-3', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `tngtech/deepseek-r1t2-chimera`."""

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
    model_id='tngtech/deepseek-r1t2-chimera',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='tngtech/deepseek-r1t2-chimera',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=131072,
    is_open_weight=True,
    prompt_price_per_m='1.00',
    completion_price_per_m='2.62',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'max_tokens', 'min_p', 'presence_penalty', 'reasoning', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'top_k', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='tngtech-deepseek-r1t2-chimera',
    model_id='tngtech/deepseek-r1t2-chimera',
    name='TNG: DeepSeek R1T2 Chimera',
    provider='tngtech',
    year=2025,
    spike='cot-reasoning',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='tngtech/deepseek-r1t2-chimera', spike='cot-reasoning', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Extended chain-of-thought mathematical and logical reasoning.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/tngtech/deepseek-r1t2-chimera', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

"""Mind formalization and `%OpenRouter.stub` for `baidu/ernie-light-dt-1.0-intl`."""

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
    model_id='baidu/ernie-light-dt-1.0-intl',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='baidu/ernie-light-dt-1.0-intl-20261110',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1024000,
    is_open_weight=False,
    prompt_price_per_m='1.13',
    completion_price_per_m='3.94',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'reasoning_effort', 'response_format', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='baidu-ernie-light-dt-1-0-intl',
    model_id='baidu/ernie-light-dt-1.0-intl',
    name='Baidu: ERNIE-Light-DT-1.0',
    provider='baidu',
    year=2026,
    spike='general-agent',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='baidu/ernie-light-dt-1.0-intl', spike='general-agent', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Multimodal instruction-following and tool-calling agent.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/baidu/ernie-light-dt-1.0-intl', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

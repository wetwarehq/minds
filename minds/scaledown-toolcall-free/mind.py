"""Mind formalization and `%OpenRouter.stub` for `scaledown/toolcall:free`."""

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
    model_id='scaledown/toolcall:free',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='scaledown/toolcall-20261201',
    modality='text->text',
    input_modalities=('text',),
    output_modalities=('text',),
    context_length=1000000,
    is_open_weight=False,
    prompt_price_per_m='0.00',
    completion_price_per_m='0.00',
    supported_parameters=('tool_choice', 'tools'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='scaledown-toolcall-free',
    model_id='scaledown/toolcall:free',
    name='ScaleDown: Toolcall (free)',
    provider='scaledown',
    year=2026,
    spike='tool-only',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='scaledown/toolcall:free', spike='tool-only', endpoint='/api/v1/chat/completions', modality='text->text', dsm_shards=0>",
    capability_summary='Constrained Decoding Model (CDM) that emits strictly valid tool calls and zero prose.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/scaledown/toolcall:free', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

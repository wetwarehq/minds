"""Mind formalization and `%OpenRouter.stub` for `mistralai/codestral-2508`."""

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
    model_id='mistralai/codestral-2508',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='mistralai/codestral-2508',
    modality='text+file->text',
    input_modalities=('text', 'file'),
    output_modalities=('text',),
    context_length=256000,
    is_open_weight=False,
    prompt_price_per_m='0.30',
    completion_price_per_m='0.90',
    supported_parameters=('frequency_penalty', 'max_tokens', 'prediction', 'presence_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=('mistralai/codestral-2508:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='mistralai-codestral-2508',
    model_id='mistralai/codestral-2508',
    name='Mistral: Codestral 2508',
    provider='mistralai',
    year=2025,
    spike='fim-code',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='mistralai/codestral-2508', spike='fim-code', endpoint='/api/v1/chat/completions', modality='text+file->text', dsm_shards=0>",
    capability_summary='Low-latency fill-in-the-middle and repository code completion specialist.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/mistralai/codestral-2508', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

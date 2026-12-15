"""Mind formalization and `%OpenRouter.stub` for `moonshotai/kimi-k3.1-pro`."""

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
    model_id='moonshotai/kimi-k3.1-pro',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='moonshotai/kimi-k3.1-pro-20261023',
    modality='text+image+video->text',
    input_modalities=('text', 'image', 'video'),
    output_modalities=('text',),
    context_length=1048576,
    is_open_weight=True,
    prompt_price_per_m='0.21',
    completion_price_per_m='8.10',
    supported_parameters=('frequency_penalty', 'include_reasoning', 'logit_bias', 'logprobs', 'max_tokens', 'min_p', 'parallel_tool_calls', 'presence_penalty', 'reasoning', 'reasoning_effort', 'repetition_penalty', 'response_format', 'seed', 'stop', 'structured_outputs', 'temperature', 'tool_choice', 'tools', 'top_k', 'top_logprobs', 'top_p'),
    variants=('moonshotai/kimi-k3.1-pro:batch',),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='moonshotai-kimi-k3-1-pro',
    model_id='moonshotai/kimi-k3.1-pro',
    name='MoonshotAI: Kimi K3.1 Pro',
    provider='moonshotai',
    year=2026,
    spike='cad-3d',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='moonshotai/kimi-k3.1-pro', spike='cad-3d', endpoint='/api/v1/chat/completions', modality='text+image+video->text', dsm_shards=0>",
    capability_summary='3T open-weight multimodal flagship excelling at parametric CAD/Blender 3D (92.7% BenchCAD), financial reconciliation (100%), and 1M-context coding.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/moonshotai/kimi-k3.1-pro', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

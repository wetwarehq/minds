"""Mind formalization and `%OpenRouter.stub` for `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`."""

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
    model_id='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free',
    on_openrouter=True,
    endpoint=OpenRouterEndpoint.CHAT,
    canonical_slug='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning-20260428',
    modality='text+image+audio+video->text',
    input_modalities=('text', 'audio', 'image', 'video'),
    output_modalities=('text',),
    context_length=256000,
    is_open_weight=True,
    prompt_price_per_m='0.00',
    completion_price_per_m='0.00',
    supported_parameters=('include_reasoning', 'max_tokens', 'reasoning', 'seed', 'temperature', 'tool_choice', 'tools', 'top_p'),
    variants=(),
    catalog_snapshot_date='2026-12-14',
)

SPEC = MindSpec(
    slug='nvidia-nemotron-3-nano-omni-30b-a3b-reasoning-free',
    model_id='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free',
    name='NVIDIA: Nemotron 3 Nano Omni (free)',
    provider='nvidia',
    year=2026,
    spike='edge-open',
    tier=FormalizationTier.BOUNDED,
    formalism="M = <id='nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free', spike='edge-open', endpoint='/api/v1/chat/completions', modality='text+image+audio+video->text', dsm_shards=0>",
    capability_summary='Compact open-weight model suited for local/edge inference.',
    faithfulness_boundary='Offline-verified OpenRouter HTTP request stub and catalog metadata snapshot (2026-12-14); live inference requires OPENROUTER_API_KEY, and DSM-VI-AI behavioral polygraph shards have not yet been committed for this model.',
    openrouter=OPENROUTER_STUB,
    dsm_shard_ids=(),
    references=('https://openrouter.ai/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free', 'https://openrouter.ai/models'),
)


def selftest() -> SelftestReport:
    """Verify schema, `%OpenRouter.stub`, boundary guards, and any DSM-VI-AI shards."""
    return run_mind_selftest(SPEC)


if __name__ == "__main__":
    report = selftest()
    print(f"{report.slug}: passed={report.passed} ({report.checks} checks) — {report.summary}")

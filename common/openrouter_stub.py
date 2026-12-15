"""Shared `%OpenRouter.stub` executable witness verifier for `wetwarehq/minds`."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

from common.protocol import (
    FormalizationTier,
    MindSpec,
    NonExecutableBoundaryError,
    OpenRouterEndpoint,
    SelftestReport,
    format_form_entry,
    validate_spec,
)

REPO_ROOT = Path(__file__).resolve().parent.parent
SHARDS_DIR = REPO_ROOT / "shards"

_SHARD_INDEX_CACHE: dict[str, dict[str, Any]] | None = None


def _load_shard_index() -> dict[str, dict[str, Any]]:
    global _SHARD_INDEX_CACHE
    if _SHARD_INDEX_CACHE is None:
        index_path = SHARDS_DIR / "index.json"
        if not index_path.is_file():
            _SHARD_INDEX_CACHE = {}
        else:
            raw = json.loads(index_path.read_text(encoding="utf-8"))
            _SHARD_INDEX_CACHE = {
                entry["id"]: entry for entry in raw.get("shards", [])
            }
    return _SHARD_INDEX_CACHE


def verify_dsm_shard(shard_id: str, expected_model_id: str) -> str:
    """Verify that an empirical DSM-VI-AI shard exists, matches model & contentHash."""
    from dsm_vi_ai.x402_primitives import (
        content_hash,
        shard_body_for_hash,
        validate_shard_structure,
    )

    index = _load_shard_index()
    if shard_id not in index:
        raise AssertionError(f"DSM-VI-AI shard {shard_id!r} missing from shards/index.json")
    entry = index[shard_id]
    shard_path = SHARDS_DIR / entry["file"]
    if not shard_path.is_file():
        raise AssertionError(f"DSM-VI-AI shard file missing: {shard_path}")
    shard = json.loads(shard_path.read_text(encoding="utf-8"))
    if shard.get("model") != expected_model_id:
        raise AssertionError(
            f"Shard {shard_id!r} model {shard.get('model')!r} != {expected_model_id!r}"
        )
    expected_hash = content_hash(shard_body_for_hash(shard))
    if shard.get("contentHash") != expected_hash:
        raise AssertionError(f"Shard {shard_id!r} contentHash mismatch")
    if entry.get("contentHash") != expected_hash:
        raise AssertionError(f"Shard {shard_id!r} index contentHash mismatch")
    inv_errors = validate_shard_structure(shard)
    if inv_errors:
        raise AssertionError(f"Shard {shard_id!r} invariant failure: {inv_errors}")
    return shard["typeSignature"]


def run_mind_selftest(spec: MindSpec) -> SelftestReport:
    """Execute deterministic `%OpenRouter.stub` and DSM-VI-AI witness checks."""
    checks = 0

    # 1. Schema validation
    schema_errors = validate_spec(spec, expected_slug=spec.slug)
    if schema_errors:
        raise AssertionError("validate_spec failed: " + "; ".join(schema_errors))
    checks += 1

    # 2. FORM ( model, spike ) rendering check
    form_line = format_form_entry(spec)
    if spec.model_id not in form_line or f'"{spec.spike}"' not in form_line:
        raise AssertionError(f"malformed FORM entry: {form_line!r}")
    checks += 1

    stub = spec.openrouter
    if stub.on_openrouter:
        # 3. Deterministic offline OpenRouter HTTP request stub check
        req = stub.build_request("Witness probe for pseudotype spike verification.")
        assert req["method"] == "POST", "method must be POST"
        assert req["url"].startswith("https://openrouter.ai/api/v1/"), "invalid URL"
        assert req["body"]["model"] == spec.model_id, "model_id mismatch in body"
        if stub.endpoint == OpenRouterEndpoint.CHAT:
            assert isinstance(req["body"].get("messages"), list) and req["body"]["messages"]
        elif stub.endpoint in (OpenRouterEndpoint.IMAGES, OpenRouterEndpoint.VIDEOS):
            assert isinstance(req["body"].get("prompt"), str) and req["body"]["prompt"]
        elif stub.endpoint == OpenRouterEndpoint.EMBEDDINGS:
            assert isinstance(req["body"].get("input"), str) and req["body"]["input"]
        elif stub.endpoint == OpenRouterEndpoint.RERANK:
            assert isinstance(req["body"].get("documents"), list) and req["body"]["documents"]
        checks += 1

        # 4. Live boundary guard: calling invoke_live() with empty key raises NonExecutableBoundaryError
        try:
            stub.invoke_live("Ping.", api_key="")
        except NonExecutableBoundaryError:
            checks += 1
        else:
            raise AssertionError("invoke_live(api_key='') must raise NonExecutableBoundaryError")
    else:
        # 3-4. Off-OpenRouter `?` boundary guard: both build_request() and invoke_live() must raise
        for fn in (lambda: stub.build_request("Ping."), lambda: stub.invoke_live("Ping.", api_key="sk-test")):
            try:
                fn()
            except NonExecutableBoundaryError:
                checks += 1
            else:
                raise AssertionError(
                    f"Off-OpenRouter mind {spec.model_id!r} must raise NonExecutableBoundaryError"
                )

    # 5. Executable-tier DSM-VI-AI empirical shard cryptographic & clinical verification
    signatures: list[str] = []
    if spec.tier == FormalizationTier.EXECUTABLE:
        for shard_id in spec.dsm_shard_ids:
            signatures.append(verify_dsm_shard(shard_id, spec.model_id))
            checks += 1

    if signatures:
        summary = f"spike={spec.spike!r} | {stub.endpoint.value} | {signatures[0]}"
    elif stub.on_openrouter:
        summary = f"spike={spec.spike!r} | {stub.endpoint.value} | mod={stub.modality}"
    else:
        summary = f"spike={spec.spike!r} | ? off-OpenRouter boundary enforced"

    return SelftestReport(
        slug=spec.slug,
        passed=True,
        checks=checks,
        summary=summary,
    )

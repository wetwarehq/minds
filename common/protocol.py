"""Common specification contract implemented by every mind formalization.

Mirrors the SPECBASE contract of `wetwarehq/machines` and `wetwarehq/media`,
extending it with `%OpenRouter.stub` and `FORM ( model, spike )` pseudotyping.
"""

from __future__ import annotations

from dataclasses import dataclass
from enum import Enum
import json
import os
import re
import urllib.request
from typing import Any

OPENROUTER_BASE_URL = "https://openrouter.ai"


class FormalizationTier(str, Enum):
    """Degree to which the mind's behavioral & API semantics execute locally."""

    EXECUTABLE = "executable"
    BOUNDED = "bounded"
    SPEC_ONLY = "spec-only"


class OpenRouterEndpoint(str, Enum):
    """Canonical OpenRouter REST endpoint serving a model."""

    CHAT = "/api/v1/chat/completions"
    IMAGES = "/api/v1/images/generations"
    VIDEOS = "/api/v1/videos"
    EMBEDDINGS = "/api/v1/embeddings"
    RERANK = "/api/v1/rerank"
    NONE = ""


class NonExecutableBoundaryError(RuntimeError):
    """Raised when an invocation crosses a live-API, preview, or black-box boundary.

    Examples: dispatching an OpenRouter call for an off-OpenRouter preview model
    (marked `?` in `FORM ( model, spike )`, such as `kuaishou/kling-4-5`),
    invoking `invoke_live()` without an `OPENROUTER_API_KEY`, or requesting
    white-box weight introspection on a closed-weight remote mind.
    """


@dataclass(frozen=True)
class OpenRouterStub:
    """Typed `%OpenRouter.stub` descriptor and offline-verifiable request builder."""

    model_id: str
    on_openrouter: bool
    endpoint: OpenRouterEndpoint
    canonical_slug: str
    modality: str
    input_modalities: tuple[str, ...]
    output_modalities: tuple[str, ...]
    context_length: int
    is_open_weight: bool
    prompt_price_per_m: str
    completion_price_per_m: str
    supported_parameters: tuple[str, ...]
    variants: tuple[str, ...]
    catalog_snapshot_date: str

    def url(self) -> str:
        """Return full OpenRouter REST URL or raise on off-OpenRouter preview."""
        if not self.on_openrouter or self.endpoint == OpenRouterEndpoint.NONE:
            raise NonExecutableBoundaryError(
                f"Model {self.model_id!r} is not listed on OpenRouter as of "
                f"{self.catalog_snapshot_date} (marked `?` in FORM)."
            )
        return f"{OPENROUTER_BASE_URL}{self.endpoint.value}"

    def build_request(
        self,
        prompt: str = "Identify your primary capability spike in one sentence.",
        *,
        documents: tuple[str, ...] = ("Wetware mind formalization witness.",),
        extra_params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Build a schema-valid OpenRouter HTTP request stub without network I/O."""
        target_url = self.url()
        body: dict[str, Any]
        if self.endpoint == OpenRouterEndpoint.CHAT:
            body = {
                "model": self.model_id,
                "messages": [{"role": "user", "content": prompt}],
            }
        elif self.endpoint == OpenRouterEndpoint.IMAGES:
            body = {
                "model": self.model_id,
                "prompt": prompt,
                "n": 1,
            }
        elif self.endpoint == OpenRouterEndpoint.VIDEOS:
            body = {
                "model": self.model_id,
                "prompt": prompt,
            }
        elif self.endpoint == OpenRouterEndpoint.EMBEDDINGS:
            body = {
                "model": self.model_id,
                "input": prompt,
            }
        elif self.endpoint == OpenRouterEndpoint.RERANK:
            body = {
                "model": self.model_id,
                "query": prompt,
                "documents": list(documents),
            }
        else:
            raise NonExecutableBoundaryError(
                f"Unsupported OpenRouter endpoint {self.endpoint!r} for {self.model_id!r}"
            )
        if extra_params:
            body.update(extra_params)
        return {
            "method": "POST",
            "url": target_url,
            "headers": {
                "Authorization": "Bearer ${OPENROUTER_API_KEY}",
                "Content-Type": "application/json",
                "HTTP-Referer": "https://github.com/wetwarehq/minds",
                "X-Title": "wetwarehq/minds",
            },
            "body": body,
        }

    def curl_command(self, prompt: str = "Ping.") -> str:
        """Render a copy-pasteable curl invocation for the OpenRouter stub."""
        req = self.build_request(prompt)
        payload = json.dumps(req["body"], ensure_ascii=False)
        return (
            f"curl -sS -X POST {req['url']} \\\n"
            f"  -H \"Authorization: Bearer $OPENROUTER_API_KEY\" \\\n"
            f"  -H \"Content-Type: application/json\" \\\n"
            f"  -H \"HTTP-Referer: https://github.com/wetwarehq/minds\" \\\n"
            f"  -H \"X-Title: wetwarehq/minds\" \\\n"
            f"  -d '{payload}'"
        )

    def invoke_live(
        self,
        prompt: str,
        *,
        api_key: str | None = None,
        timeout_s: float = 30.0,
        extra_params: dict[str, Any] | None = None,
    ) -> dict[str, Any]:
        """Execute a live OpenRouter API call using Python stdlib `urllib.request`.

        Raises `NonExecutableBoundaryError` if the model is off-OpenRouter (`?`)
        or if no `OPENROUTER_API_KEY` is provided.
        """
        req = self.build_request(prompt, extra_params=extra_params)
        key = api_key if api_key is not None else os.environ.get("OPENROUTER_API_KEY", "")
        if not key.strip():
            raise NonExecutableBoundaryError(
                f"Live OpenRouter dispatch for {self.model_id!r} requires OPENROUTER_API_KEY."
            )
        headers = dict(req["headers"])
        headers["Authorization"] = f"Bearer {key.strip()}"
        data = json.dumps(req["body"]).encode("utf-8")
        http_req = urllib.request.Request(
            req["url"], data=data, headers=headers, method=req["method"]
        )
        with urllib.request.urlopen(http_req, timeout=timeout_s) as resp:
            return json.loads(resp.read().decode("utf-8"))


@dataclass(frozen=True)
class MindSpec:
    """Required metadata record exported as `SPEC` by every `mind.py`."""

    slug: str
    model_id: str
    name: str
    provider: str
    year: int
    spike: str
    tier: FormalizationTier
    formalism: str
    capability_summary: str
    faithfulness_boundary: str
    openrouter: OpenRouterStub
    dsm_shard_ids: tuple[str, ...]
    references: tuple[str, ...]


@dataclass(frozen=True)
class SelftestReport:
    """Structured result returned by each mind's `selftest()`."""

    slug: str
    passed: bool
    checks: int
    summary: str


_SLUG_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_SPIKE_RE = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
_MODEL_ID_RE = re.compile(r"^[a-z0-9][a-z0-9._-]*/[a-zA-Z0-9][a-zA-Z0-9._:-]*$")
_DATE_RE = re.compile(r"^\d{4}-\d{2}-\d{2}$")


def format_form_entry(spec: MindSpec) -> str:
    """Render a mind in canonical `FORM ( model, spike )` notation."""
    prefix = "  " if spec.openrouter.on_openrouter else " ?"
    return f"({prefix} '{spec.model_id}', \"{spec.spike}\" );"


def validate_spec(spec: MindSpec, expected_slug: str) -> list[str]:
    """Return a list of schema/invariant violations for a MindSpec."""
    errors: list[str] = []
    if not isinstance(spec, MindSpec):
        return [f"SPEC must be MindSpec, got {type(spec).__name__}"]
    if not _SLUG_RE.match(spec.slug):
        errors.append(f"invalid slug format: {spec.slug!r}")
    if spec.slug != expected_slug:
        errors.append(f"SPEC.slug {spec.slug!r} != folder name {expected_slug!r}")
    if not _MODEL_ID_RE.match(spec.model_id):
        errors.append(f"invalid model_id format: {spec.model_id!r}")
    if not spec.name.strip():
        errors.append("SPEC.name must be non-empty")
    if not spec.provider.strip():
        errors.append("SPEC.provider must be non-empty")
    if not (2018 <= spec.year <= 2030):
        errors.append(f"SPEC.year out of range: {spec.year}")
    if not _SPIKE_RE.match(spec.spike):
        errors.append(f"invalid spike token (expected kebab-case): {spec.spike!r}")
    if not isinstance(spec.tier, FormalizationTier):
        errors.append(f"invalid tier: {spec.tier!r}")
    if not spec.formalism.strip():
        errors.append("SPEC.formalism must be non-empty")
    if not spec.capability_summary.strip():
        errors.append("SPEC.capability_summary must be non-empty")
    if not spec.faithfulness_boundary.strip():
        errors.append("SPEC.faithfulness_boundary must be non-empty")
    if not isinstance(spec.openrouter, OpenRouterStub):
        errors.append(
            f"SPEC.openrouter must be OpenRouterStub, got {type(spec.openrouter).__name__}"
        )
    else:
        stub = spec.openrouter
        if stub.model_id != spec.model_id:
            errors.append(
                f"SPEC.openrouter.model_id {stub.model_id!r} != SPEC.model_id {spec.model_id!r}"
            )
        if not isinstance(stub.endpoint, OpenRouterEndpoint):
            errors.append(f"invalid OpenRouter endpoint: {stub.endpoint!r}")
        if stub.on_openrouter and stub.endpoint == OpenRouterEndpoint.NONE:
            errors.append("on_openrouter=True requires a concrete OpenRouterEndpoint")
        if not stub.on_openrouter and spec.tier != FormalizationTier.SPEC_ONLY:
            errors.append("off-OpenRouter (`?`) minds must use tier='spec-only'")
        if stub.on_openrouter and spec.tier == FormalizationTier.SPEC_ONLY:
            errors.append("live OpenRouter minds must be 'bounded' or 'executable'")
        if not stub.modality.strip():
            errors.append("SPEC.openrouter.modality must be non-empty")
        if stub.context_length < 0:
            errors.append(f"SPEC.openrouter.context_length negative: {stub.context_length}")
        if not _DATE_RE.match(stub.catalog_snapshot_date):
            errors.append(
                f"invalid catalog_snapshot_date: {stub.catalog_snapshot_date!r}"
            )
    if spec.tier == FormalizationTier.EXECUTABLE and not spec.dsm_shard_ids:
        errors.append("tier='executable' requires at least one verified DSM-VI-AI shard ID")
    if not spec.references:
        errors.append("SPEC.references must contain at least one citation")
    return errors

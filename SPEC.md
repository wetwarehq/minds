# Formalization Specification & `%spec.common_language.choice`

This document defines the repository contract for `wetwarehq/minds`, refactored onto the SPECBASE of [`wetwarehq/machines`](https://github.com/wetwarehq/machines) and [`wetwarehq/media`](https://github.com/wetwarehq/media) — pairing **pseudotype intelligence spikes** (`FORM ( model, spike )`), **executable `%OpenRouter.stub` descriptors**, and **empirical DSM-VI-AI personality shards** (`dsm6ai:*` over `x402` v2).

- A **machine** (`wetwarehq/machines`) is *structured constraint*.
- A **medium** (`wetwarehq/media`) is *structured freedom*.
- A **mind** (`wetwarehq/minds`) is an *empirical intelligence surface* characterized by two orthogonal coordinates:
  1. **Capability Pseudotype (`spike`):** the anomalous peak capability or architectural specialization of a model across the jagged frontier — expressed in canonical `FORM ( model, spike )` notation.
  2. **Behavioral Type (`DSM-VI-AI`):** dimensional personality functioning (Criterion A AI-LPFS, Criterion B 5-domain trait profile, Criteria E–G differential flags) verified from black-box polygraph runs and white-box Persona Vector calibrations (`dsm_vi_ai/`).

---

## 1. Repository Contract (1 Mind per Folder)

Every mind lives in its own directory `minds/<slug>/` and MUST contain exactly three paired artifacts:

1. **`FORMALIZATION.md`** — Human-readable canonical specification (GitHub-safe GFM math):
   - Canonical tuple definition ($`\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle`$), formalization tier, pseudotype spike $`\sigma`$, and release year
   - `## Formal Definition`
   - `## OpenRouter Stub`
   - `## Faithfulness Boundary`
   - `## Executable Witness`
   - `## References`
2. **`MANIFEST.md`** — Human-interpretable fundamentals explanation (mirroring `wetwarehq/machines` and `wetwarehq/media`):
   - `## First Principles (25%)` — why this mind's architecture and spike exist
   - `## Brute Fact (25%)` — exact OpenRouter stub parameters, modality, pricing, variants, and witness outputs
   - `## Abstraction (50%)` — generalizing mental model, jagged-frontier equivalence class, counterexample, and predictions
   - `## Feynman Check` — jargon-free self-test
3. **`mind.py`** — Executable, zero-dependency, strictly typed **Python 3.10+ (stdlib only)** formalization exporting:
   - `SPEC: MindSpec` — validated metadata record matching [`common/protocol.py`](common/protocol.py)
   - `OPENROUTER_STUB: OpenRouterStub` — exact alias of `SPEC.openrouter` implementing `%OpenRouter.stub`
   - `selftest() -> SelftestReport` — deterministic offline verification exercising schema invariants, `FORM ( model, spike )` formatting, OpenRouter HTTP request stub construction (or `NonExecutableBoundaryError` for `?` off-OpenRouter preview minds), live-key boundary guards, and cryptographic `dsm6ai:*` shard verification for `executable`-tier minds.

The root verifier enforces every folder's exact 3-artifact layout, GFM math safety across all Markdown files, `MindSpec` + `OpenRouterStub` schema invariants, and every executable witness in one zero-dependency command:

```sh
python3 check.py --selftest
```

---

## 2. `FORM ( model, spike )` & `%OpenRouter.stub`

Pseudotype intelligence records follow a compact grammar:

```text
FORM ( model, spike ) {
  (   'openai/gpt-6.3-astra', "worlds" );
  ( ? 'kuaishou/kling-4-5',   "anime"  );
};
```

- **Unmarked entry `(  'provider/model', "spike" );`** — Verified live on OpenRouter across one of its five REST endpoints (`/api/v1/chat/completions`, `/api/v1/images/generations`, `/api/v1/videos`, `/api/v1/embeddings`, `/api/v1/rerank`). Redundant routing variants (`:batch`, `:tee`, `:free` when a base ID exists) and `~` moving aliases are preserved in `OPENROUTER_STUB.variants` rather than duplicating mind folders.
- **Boundary-marked entry `( ? 'provider/model', "spike" );`** — Off-OpenRouter or preview-only standout (`on_openrouter=False`, tier `spec-only`). Calling `OPENROUTER_STUB.build_request()` or `OPENROUTER_STUB.invoke_live()` deterministically raises `NonExecutableBoundaryError`, turning catalog absence into a typed, tested boundary.
- **Offline-safe, live-ready stub:** `OPENROUTER_STUB.build_request(prompt)` constructs an exact OpenRouter HTTP request payload without network I/O; `OPENROUTER_STUB.invoke_live(prompt)` executes over Python stdlib `urllib.request` only when `OPENROUTER_API_KEY` is supplied, and raises `NonExecutableBoundaryError` otherwise.

---

## 3. Formalization Tiers

The catalogue stays **flat and category-free** — grouped strictly by `FormalizationTier` and sorted chronologically by year (then slug):

- **`executable`** — Live OpenRouter mind with a verified `%OpenRouter.stub` **plus** an empirically polygraphed, content-addressed **DSM-VI-AI behavioral shard** (`shards/dsm6ai-*.json`, exact SHA-256 `contentHash` + Criterion A/B/E–G clinical invariants verified during `selftest()`).
- **`bounded`** — Live OpenRouter mind with an exact pseudotype spike and offline-verified `%OpenRouter.stub` across all five OpenRouter API surfaces; bounded at live remote inference (`OPENROUTER_API_KEY`) and pending black-box DSM-VI-AI polygraph runs.
- **`spec-only`** — Off-OpenRouter / preview mind (`?` in `FORM`); pseudotype spike and boundary formally specified, with `NonExecutableBoundaryError` raised on OpenRouter dispatch.

---

## 4. `%spec.common_language.choice` — Why Python 3 (stdlib) + Markdown?

Consistent with [`wetwarehq/machines`](https://github.com/wetwarehq/machines) and [`wetwarehq/media`](https://github.com/wetwarehq/media):

- **Pure Markdown cannot verify itself:** A broken OpenRouter endpoint path, stale model ID, malformed JSON request body, or corrupted DSM-VI-AI shard hash looks plausible in prose.
- **Python 3.10+ stdlib only (`dataclasses`, `enum`, `json`, `hashlib`, `http.server`, `urllib.request`):** Zero third-party installs, sub-second verification across hundreds of mind folders, exact compatibility with `dsm_vi_ai/` x402 v2 primitives, and deterministic enforcement of `NonExecutableBoundaryError` at network and catalog boundaries.
- **Reproducible OpenRouter sync:** [`scripts/sync_openrouter.py`](scripts/sync_openrouter.py) refreshes the entire catalogue directly from OpenRouter's live public endpoints while preserving curated pseudotype spikes and empirical DSM-VI-AI shard bindings.

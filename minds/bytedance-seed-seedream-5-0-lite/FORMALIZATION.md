# ByteDance Seed: Seedream 5.0 Lite

- **Slug:** `bytedance-seed-seedream-5-0-lite`
- **Model ID:** `bytedance-seed/seedream-5-0-lite`
- **Provider:** `bytedance-seed`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-image"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{bytedance-seed/seedream-5-0-lite}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-image}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->image` to `/api/v1/images/generations`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'bytedance-seed/seedream-5-0-lite', "fast-image" );
};
```

**Observed capability profile:** Seedream 5.0 Lite is an image generation model from ByteDance Seed. It is suited for professional visual creation that benefits from web-connected retrieval, complex-prompt comprehension, visual references, and broad knowledge...

## OpenRouter Stub

```sh
python3 check.py --mind bytedance-seed-seedream-5-0-lite
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/images/generations`
- **Model ID:** `bytedance-seed/seedream-5-0-lite` (canonical slug `bytedance-seed/seedream-5-0-lite`)
- **Modality:** `text+image->image`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `aspect_ratio`, `input_references`, `n`, `output_format`, `resolution`, `seed`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `bytedance-seed/seedream-5-0-lite`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'bytedance-seed/seedream-5-0-lite', "fast-image" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/images/generations` request stub for `bytedance-seed/seedream-5-0-lite`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/bytedance-seed/seedream-5-0-lite
- https://openrouter.ai/models

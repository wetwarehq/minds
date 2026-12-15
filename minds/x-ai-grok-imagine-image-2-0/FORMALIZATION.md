# xAI: Grok Imagine Image 2.0

- **Slug:** `x-ai-grok-imagine-image-2-0`
- **Model ID:** `x-ai/grok-imagine-image-2.0`
- **Provider:** `x-ai`
- **Year:** 2026
- **Pseudotype Spike:** `"imagine-image"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{x-ai/grok-imagine-image-2.0}`$ is the canonical model identifier;
- $`\sigma = \texttt{imagine-image}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->image` to `/api/v1/images/generations`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'x-ai/grok-imagine-image-2.0', "imagine-image" );
};
```

**Observed capability profile:** Grok Imagine Image 2.0 is an image generation and editing model from xAI. It is suited for creating images from text prompts and editing images from references, with low and...

## OpenRouter Stub

```sh
python3 check.py --mind x-ai-grok-imagine-image-2-0
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/images/generations`
- **Model ID:** `x-ai/grok-imagine-image-2.0` (canonical slug `x-ai/grok-imagine-image-2.0`)
- **Modality:** `text+image->image`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `aspect_ratio`, `input_references`, `n`, `quality`, `resolution`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `x-ai/grok-imagine-image-2.0`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'x-ai/grok-imagine-image-2.0', "imagine-image" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/images/generations` request stub for `x-ai/grok-imagine-image-2.0`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/x-ai/grok-imagine-image-2.0
- https://openrouter.ai/models

# Recraft: Recraft V4 Styles Vector

- **Slug:** `recraft-recraft-v4-styles-vector`
- **Model ID:** `recraft/recraft-v4-styles-vector`
- **Provider:** `recraft`
- **Year:** 2026
- **Pseudotype Spike:** `"style-vectors"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{recraft/recraft-v4-styles-vector}`$ is the canonical model identifier;
- $`\sigma = \texttt{style-vectors}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->image` to `/api/v1/images/generations`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'recraft/recraft-v4-styles-vector', "style-vectors" );
};
```

**Observed capability profile:** Recraft V4 Styles Vector is a style-consistent image generation model from Recraft. Every request requires at least one style reference image and generates a new image that reproduces the reference's...

## OpenRouter Stub

```sh
python3 check.py --mind recraft-recraft-v4-styles-vector
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/images/generations`
- **Model ID:** `recraft/recraft-v4-styles-vector` (canonical slug `recraft/recraft-v4-styles-vector`)
- **Modality:** `text+image->image`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `aspect_ratio`, `input_references`, `n`, `output_format`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `recraft/recraft-v4-styles-vector`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'recraft/recraft-v4-styles-vector', "style-vectors" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/images/generations` request stub for `recraft/recraft-v4-styles-vector`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/recraft/recraft-v4-styles-vector
- https://openrouter.ai/models

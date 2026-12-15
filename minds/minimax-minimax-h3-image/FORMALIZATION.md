# MiniMax: MiniMax H3 Image

- **Slug:** `minimax-minimax-h3-image`
- **Model ID:** `minimax/minimax-h3-image`
- **Provider:** `minimax`
- **Year:** 2026
- **Pseudotype Spike:** `"pro-image"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{minimax/minimax-h3-image}`$ is the canonical model identifier;
- $`\sigma = \texttt{pro-image}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->image` to `/api/v1/images/generations`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'minimax/minimax-h3-image', "pro-image" );
};
```

**Observed capability profile:** MiniMax H3 Image is MiniMax's image generation and editing model. It creates images from text prompts and edits or composes images from 1 to 16 reference images, with output up...

## OpenRouter Stub

```sh
python3 check.py --mind minimax-minimax-h3-image
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/images/generations`
- **Model ID:** `minimax/minimax-h3-image` (canonical slug `minimax/minimax-h3-image`)
- **Modality:** `text+image->image`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `aspect_ratio`, `input_references`, `n`, `output_format`, `resolution`, `size`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `minimax/minimax-h3-image`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'minimax/minimax-h3-image', "pro-image" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/images/generations` request stub for `minimax/minimax-h3-image`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/minimax/minimax-h3-image
- https://openrouter.ai/models

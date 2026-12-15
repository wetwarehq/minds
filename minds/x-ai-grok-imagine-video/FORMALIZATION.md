# SpaceXSI: Grok Imagine Video

- **Slug:** `x-ai-grok-imagine-video`
- **Model ID:** `x-ai/grok-imagine-video`
- **Provider:** `x-ai`
- **Year:** 2026
- **Pseudotype Spike:** `"video-gen"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{x-ai/grok-imagine-video}`$ is the canonical model identifier;
- $`\sigma = \texttt{video-gen}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'x-ai/grok-imagine-video', "video-gen" );
};
```

**Observed capability profile:** Grok Imagine Video is SpaceXSI's fast, text-, image-, and reference-conditioned video generation model. It produces short videos (1–15 seconds, 24 fps) at 480p or 720p across seven aspect ratios -...

## OpenRouter Stub

```sh
python3 check.py --mind x-ai-grok-imagine-video
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `x-ai/grok-imagine-video` (canonical slug `x-ai/grok-imagine-video-20260512`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `x-ai/grok-imagine-video`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'x-ai/grok-imagine-video', "video-gen" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `x-ai/grok-imagine-video`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/x-ai/grok-imagine-video
- https://openrouter.ai/models

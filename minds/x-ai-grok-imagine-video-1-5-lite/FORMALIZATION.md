# SpaceXSI: Grok Imagine Video 1.5 Lite

- **Slug:** `x-ai-grok-imagine-video-1-5-lite`
- **Model ID:** `x-ai/grok-imagine-video-1.5-lite`
- **Provider:** `x-ai`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{x-ai/grok-imagine-video-1.5-lite}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'x-ai/grok-imagine-video-1.5-lite', "fast-video" );
};
```

**Observed capability profile:** Grok Imagine Video 1.5 Lite is a faster, lower-cost video generation model from SpaceXSI, distilled from Grok Imagine Video 1.5. It supports text-to-video and image-to-video, trading some quality for speed...

## OpenRouter Stub

```sh
python3 check.py --mind x-ai-grok-imagine-video-1-5-lite
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `x-ai/grok-imagine-video-1.5-lite` (canonical slug `x-ai/grok-imagine-video-1.5-lite-20261001`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `x-ai/grok-imagine-video-1.5-lite`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'x-ai/grok-imagine-video-1.5-lite', "fast-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `x-ai/grok-imagine-video-1.5-lite`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/x-ai/grok-imagine-video-1.5-lite
- https://openrouter.ai/models

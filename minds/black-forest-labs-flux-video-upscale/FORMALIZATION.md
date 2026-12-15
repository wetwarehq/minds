# Black Forest Labs: FLUX Video Upscale

- **Slug:** `black-forest-labs-flux-video-upscale`
- **Model ID:** `black-forest-labs/flux-video-upscale`
- **Provider:** `black-forest-labs`
- **Year:** 2026
- **Pseudotype Spike:** `"video-upscale"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{black-forest-labs/flux-video-upscale}`$ is the canonical model identifier;
- $`\sigma = \texttt{video-upscale}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `video->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'black-forest-labs/flux-video-upscale', "video-upscale" );
};
```

**Observed capability profile:** FLUX Video Upscale is a video upscaling model from Black Forest Labs. It enlarges a single source video by 1.5× to 3× while preserving its duration, with an optional prompt...

## OpenRouter Stub

```sh
python3 check.py --mind black-forest-labs-flux-video-upscale
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `black-forest-labs/flux-video-upscale` (canonical slug `black-forest-labs/flux-video-upscale-20260819`)
- **Modality:** `video->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `black-forest-labs/flux-video-upscale`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'black-forest-labs/flux-video-upscale', "video-upscale" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `black-forest-labs/flux-video-upscale`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/black-forest-labs/flux-video-upscale
- https://openrouter.ai/models

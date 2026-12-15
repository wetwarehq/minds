# Black Forest Labs: FLUX Video Edit

- **Slug:** `black-forest-labs-flux-video-edit`
- **Model ID:** `black-forest-labs/flux-video-edit`
- **Provider:** `black-forest-labs`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-video-edit"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{black-forest-labs/flux-video-edit}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-video-edit}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+video->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'black-forest-labs/flux-video-edit', "fast-video-edit" );
};
```

**Observed capability profile:** FLUX Video Edit [fast] takes a source video and an edit prompt and returns a precisely edited video. Add, remove, or replace objects and characters, rebuild the setting, edit on-screen...

## OpenRouter Stub

```sh
python3 check.py --mind black-forest-labs-flux-video-edit
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `black-forest-labs/flux-video-edit` (canonical slug `black-forest-labs/flux-video-edit-20260910`)
- **Modality:** `text+video->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `black-forest-labs/flux-video-edit`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'black-forest-labs/flux-video-edit', "fast-video-edit" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `black-forest-labs/flux-video-edit`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/black-forest-labs/flux-video-edit
- https://openrouter.ai/models

# HeyGen: Avatar IV

- **Slug:** `heygen-avatar-iv`
- **Model ID:** `heygen/avatar-iv`
- **Provider:** `heygen`
- **Year:** 2026
- **Pseudotype Spike:** `"photo-lipsync"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{heygen/avatar-iv}`$ is the canonical model identifier;
- $`\sigma = \texttt{photo-lipsync}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `image+audio->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'heygen/avatar-iv', "photo-lipsync" );
};
```

**Observed capability profile:** HeyGen: Avatar IV is an image-to-video model that animates a single photo into an expressive, lip-synced talking-head video. Rather than only matching mouth shapes to words, it interprets the vocal...

## OpenRouter Stub

```sh
python3 check.py --mind heygen-avatar-iv
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `heygen/avatar-iv` (canonical slug `heygen/avatar-iv-20260625`)
- **Modality:** `image+audio->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `heygen/avatar-iv`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'heygen/avatar-iv', "photo-lipsync" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `heygen/avatar-iv`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/heygen/avatar-iv
- https://openrouter.ai/models

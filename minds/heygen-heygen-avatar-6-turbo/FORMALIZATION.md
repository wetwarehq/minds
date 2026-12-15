# HeyGen: Avatar 6 Turbo

- **Slug:** `heygen-heygen-avatar-6-turbo`
- **Model ID:** `heygen/heygen-avatar-6-turbo`
- **Provider:** `heygen`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-avatars"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{heygen/heygen-avatar-6-turbo}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-avatars}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `audio->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'heygen/heygen-avatar-6-turbo', "fast-avatars" );
};
```

**Observed capability profile:** HeyGen: Avatar 6 Turbo is the faster, lower-cost variant of HeyGen's Avatar 6 avatar video model. It turns a single photo, a short reference video, or both into a lip-synced...

## OpenRouter Stub

```sh
python3 check.py --mind heygen-heygen-avatar-6-turbo
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `heygen/heygen-avatar-6-turbo` (canonical slug `heygen/heygen-avatar-6-turbo-20261117`)
- **Modality:** `audio->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `heygen/heygen-avatar-6-turbo`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'heygen/heygen-avatar-6-turbo', "fast-avatars" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `heygen/heygen-avatar-6-turbo`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/heygen/heygen-avatar-6-turbo
- https://openrouter.ai/models

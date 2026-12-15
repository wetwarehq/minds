# HeyGen: Avatar 6

- **Slug:** `heygen-heygen-avatar-6`
- **Model ID:** `heygen/heygen-avatar-6`
- **Provider:** `heygen`
- **Year:** 2026
- **Pseudotype Spike:** `"avatars"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{heygen/heygen-avatar-6}`$ is the canonical model identifier;
- $`\sigma = \texttt{avatars}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `audio->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'heygen/heygen-avatar-6', "avatars" );
};
```

**Observed capability profile:** HeyGen: Avatar 6 is HeyGen's avatar video model for turning a single photo, a short reference video, or both into an expressive, lip-synced talking video driven by a supplied audio...

## OpenRouter Stub

```sh
python3 check.py --mind heygen-heygen-avatar-6
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `heygen/heygen-avatar-6` (canonical slug `heygen/heygen-avatar-6-20261117`)
- **Modality:** `audio->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `heygen/heygen-avatar-6`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'heygen/heygen-avatar-6', "avatars" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `heygen/heygen-avatar-6`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/heygen/heygen-avatar-6
- https://openrouter.ai/models

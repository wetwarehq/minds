# Kuaishou: Kling 4.5 (Preview)

- **Slug:** `kuaishou-kling-4-5`
- **Model ID:** `kuaishou/kling-4-5`
- **Provider:** `kuaishou`
- **Year:** 2026
- **Pseudotype Spike:** `"anime"`
- **Formalization Tier:** `spec-only`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{kuaishou/kling-4-5}`$ is the canonical model identifier;
- $`\sigma = \texttt{anime}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->video` to `NONE (off-OpenRouter preview)`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  ( ? 'kuaishou/kling-4-5', "anime" );
};
```

**Observed capability profile:** Early-access preview of Kuaishou's Kling 4.5 audio-video generation model (up to 45s single-pass clips from text or a single start frame, topping Higgsfield Arena's animation leaderboard by 81 points on anime fights, smear frames, and impact frames). Not yet listed on OpenRouter as of 2026-12-14 (marked `?` in FORM).

## OpenRouter Stub

- **Status:** Off-OpenRouter preview (`?` in `FORM`, snapshot `2026-12-14`)
- **Model ID:** `kuaishou/kling-4-5`
- **Modality:** `text+image->video`
- **Dispatch Behavior:** Calling `OPENROUTER_STUB.build_request()` or `OPENROUTER_STUB.invoke_live()` raises `NonExecutableBoundaryError` until an official OpenRouter listing exists.

## Faithfulness Boundary

`kuaishou/kling-4-5` is not listed in OpenRouter's live catalog as of `2026-12-14` (`?` boundary). Any attempt to dispatch an OpenRouter HTTP request raises `NonExecutableBoundaryError`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) with `tier='spec-only'` and `on_openrouter=False`.
2. Verifies canonical `FORM` rendering: `( ? 'kuaishou/kling-4-5', "anime" );`.
3. Asserts both `OPENROUTER_STUB.build_request()` and `OPENROUTER_STUB.invoke_live()` raise `NonExecutableBoundaryError`.

## References

- https://alphasignal.ai/news/kuaishou-s-kling-4-5-tops-animation-leaderboard-beating-every-rival-by-81-points
- https://gameslash.app/en/item/kling-4-5-preview-anime-one-image
- https://openrouter.ai/models

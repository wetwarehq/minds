# ByteDance: Seedance 2.5

- **Slug:** `bytedance-seedance-2-5`
- **Model ID:** `bytedance/seedance-2.5`
- **Provider:** `bytedance`
- **Year:** 2026
- **Pseudotype Spike:** `"story-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{bytedance/seedance-2.5}`$ is the canonical model identifier;
- $`\sigma = \texttt{story-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->video` to `/api/v1/videos`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'bytedance/seedance-2.5', "story-video" );
};
```

**Observed capability profile:** Seedance 2.5 is a video generation model from ByteDance. It is suited for long-form storytelling, multimodal reference-based generation, video editing, and video extension. It supports first-frame and first-and-last-frame control, up...

## OpenRouter Stub

```sh
python3 check.py --mind bytedance-seedance-2-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/videos`
- **Model ID:** `bytedance/seedance-2.5` (canonical slug `bytedance/seedance-2.5-20260807`)
- **Modality:** `text->video`
- **Context Window:** n/a (non-token context or unlisted)
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `n/a USD`, completion `n/a USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** None exposed in catalog snapshot

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `bytedance/seedance-2.5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'bytedance/seedance-2.5', "story-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/videos` request stub for `bytedance/seedance-2.5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/bytedance/seedance-2.5
- https://openrouter.ai/models

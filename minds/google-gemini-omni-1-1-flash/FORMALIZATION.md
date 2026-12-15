# Google: Gemini Omni 1.1 Flash

- **Slug:** `google-gemini-omni-1-1-flash`
- **Model ID:** `google/gemini-omni-1.1-flash`
- **Provider:** `google`
- **Year:** 2026
- **Pseudotype Spike:** `"clip-edit"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{google/gemini-omni-1.1-flash}`$ is the canonical model identifier;
- $`\sigma = \texttt{clip-edit}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text+video` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/gemini-omni-1.1-flash', "clip-edit" );
};
```

**Observed capability profile:** Gemini Omni 1.1 Flash is Google's native multimodal video generation and editing model, the generally available successor to Gemini Omni Flash Preview. It is suited for text-to-video, image-to-video, first and...

## OpenRouter Stub

```sh
python3 check.py --mind google-gemini-omni-1-1-flash
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `google/gemini-omni-1.1-flash` (canonical slug `google/gemini-omni-1.1-flash-20260911`)
- **Modality:** `text+image+video->text+video`
- **Context Window:** `131,072` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `1.50 USD`, completion `9.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `seed`, `temperature`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `google/gemini-omni-1.1-flash`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/gemini-omni-1.1-flash', "clip-edit" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `google/gemini-omni-1.1-flash`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/google/gemini-omni-1.1-flash
- https://openrouter.ai/models

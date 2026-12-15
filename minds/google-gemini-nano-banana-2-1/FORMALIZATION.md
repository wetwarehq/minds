# Google: Nano Banana 2.1

- **Slug:** `google-gemini-nano-banana-2-1`
- **Model ID:** `google/gemini-nano-banana-2.1`
- **Provider:** `google`
- **Year:** 2026
- **Pseudotype Spike:** `"image-edit"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{google/gemini-nano-banana-2.1}`$ is the canonical model identifier;
- $`\sigma = \texttt{image-edit}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text+image` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/gemini-nano-banana-2.1', "image-edit" );
};
```

**Observed capability profile:** Nano Banana 2.1 (Gemini Nano Banana 2.1) is Google's image generation and editing model on the Flash tier, succeeding Nano Banana 2 and Nano Banana Pro. It improves product recontextualization,...

## OpenRouter Stub

```sh
python3 check.py --mind google-gemini-nano-banana-2-1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `google/gemini-nano-banana-2.1` (canonical slug `google/gemini-nano-banana-2.1-20261006`)
- **Modality:** `text+image->text+image`
- **Context Window:** `65,536` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `1.50 USD`, completion `7.50 USD`
- **Collapsed Variants:** `google/gemini-nano-banana-2.1:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `seed`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `google/gemini-nano-banana-2.1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/gemini-nano-banana-2.1', "image-edit" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `google/gemini-nano-banana-2.1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/google/gemini-nano-banana-2.1
- https://openrouter.ai/models

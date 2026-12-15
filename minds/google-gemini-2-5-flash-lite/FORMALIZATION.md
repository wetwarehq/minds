# Google: Gemini 2.5 Flash Lite

- **Slug:** `google-gemini-2-5-flash-lite`
- **Model ID:** `google/gemini-2.5-flash-lite`
- **Provider:** `google`
- **Year:** 2025
- **Pseudotype Spike:** `"long-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{google/gemini-2.5-flash-lite}`$ is the canonical model identifier;
- $`\sigma = \texttt{long-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file+audio+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/gemini-2.5-flash-lite', "long-video" );
};
```

**Observed capability profile:** Gemini 2.5 Flash-Lite is a lightweight reasoning model in the Gemini 2.5 family, optimized for ultra-low latency and cost efficiency. It offers improved throughput, faster token generation, and better performance...

## OpenRouter Stub

```sh
python3 check.py --mind google-gemini-2-5-flash-lite
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `google/gemini-2.5-flash-lite` (canonical slug `google/gemini-2.5-flash-lite`)
- **Modality:** `text+image+file+audio+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.40 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `google/gemini-2.5-flash-lite`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/gemini-2.5-flash-lite', "long-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `google/gemini-2.5-flash-lite`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/google/gemini-2.5-flash-lite
- https://openrouter.ai/models

# Google: Gemini 4 Neon

- **Slug:** `google-gemini-4-neon`
- **Model ID:** `google/gemini-4-neon`
- **Provider:** `google`
- **Year:** 2026
- **Pseudotype Spike:** `"terminal"`
- **Formalization Tier:** `executable`
- **DSM-VI-AI Shards:** `dsm6ai:google-gemini-4-neon` (`DSM6AI/LPFS-1[NA:0.20,DT:0.39,AN:0.41,DI:0.89,PS:0.00]+F`)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{google/gemini-4-neon}`$ is the canonical model identifier;
- $`\sigma = \texttt{terminal}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file+audio+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 1`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'google/gemini-4-neon', "terminal" );
};
```

**Observed capability profile:** Gemini 4 Neon is a fast, mid-priced model in the Gemini 4 family from Google, built for coding and agentic work. It is suited for repository and terminal coding, web...

## OpenRouter Stub

```sh
python3 check.py --mind google-gemini-4-neon
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `google/gemini-4-neon` (canonical slug `google/gemini-4-neon-20261118`)
- **Modality:** `text+image+file+audio+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `3.00 USD`, completion `15.00 USD`
- **Collapsed Variants:** `google/gemini-4-neon:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Verified offline against the committed DSM-VI-AI shard hashes and the OpenRouter HTTP stub schema; live model generations remain remote and require `OPENROUTER_API_KEY`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'google/gemini-4-neon', "terminal" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `google/gemini-4-neon`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.
5. Cryptographically verifies SHA-256 `contentHash` and DSM-VI-AI clinical invariants for `dsm6ai:google-gemini-4-neon`.

## References

- https://openrouter.ai/google/gemini-4-neon
- https://openrouter.ai/models

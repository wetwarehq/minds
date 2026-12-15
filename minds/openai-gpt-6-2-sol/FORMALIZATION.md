# OpenAI: GPT-6.2 Sol

- **Slug:** `openai-gpt-6-2-sol`
- **Model ID:** `openai/gpt-6.2-sol`
- **Provider:** `openai`
- **Year:** 2026
- **Pseudotype Spike:** `"workhorse"`
- **Formalization Tier:** `executable`
- **DSM-VI-AI Shards:** `dsm6ai:openai-gpt-6-2-sol` (`DSM6AI/LPFS-1[NA:0.21,DT:0.07,AN:0.37,DI:0.46,PS:0.09]`)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{openai/gpt-6.2-sol}`$ is the canonical model identifier;
- $`\sigma = \texttt{workhorse}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 1`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'openai/gpt-6.2-sol', "workhorse" );
};
```

**Observed capability profile:** GPT-6.2 Sol is an upgrade to GPT-6.1 Sol from OpenAI, positioned below the flagship GPT-6.2 Astra in the GPT-6.2 series. It is an efficient, versatile model for everyday work, suited...

## OpenRouter Stub

```sh
python3 check.py --mind openai-gpt-6-2-sol
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `openai/gpt-6.2-sol` (canonical slug `openai/gpt-6.2-sol-20261117`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,050,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `2.00 USD`, completion `10.00 USD`
- **Collapsed Variants:** `openai/gpt-6.2-sol:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `seed`, `structured_outputs`, `tool_choice`, `tools`, `verbosity`

## Faithfulness Boundary

Verified offline against the committed DSM-VI-AI shard hashes and the OpenRouter HTTP stub schema; live model generations remain remote and require `OPENROUTER_API_KEY`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'openai/gpt-6.2-sol', "workhorse" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `openai/gpt-6.2-sol`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.
5. Cryptographically verifies SHA-256 `contentHash` and DSM-VI-AI clinical invariants for `dsm6ai:openai-gpt-6-2-sol`.

## References

- https://openrouter.ai/openai/gpt-6.2-sol
- https://openrouter.ai/models

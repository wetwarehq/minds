# Meta: Llama 4 Maverick

- **Slug:** `meta-llama-llama-4-maverick`
- **Model ID:** `meta-llama/llama-4-maverick`
- **Provider:** `meta-llama`
- **Year:** 2025
- **Pseudotype Spike:** `"sparse-moe"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{meta-llama/llama-4-maverick}`$ is the canonical model identifier;
- $`\sigma = \texttt{sparse-moe}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'meta-llama/llama-4-maverick', "sparse-moe" );
};
```

**Observed capability profile:** Llama 4 Maverick 17B Instruct (128E) is a high-capacity multimodal language model from Meta, built on a mixture-of-experts (MoE) architecture with 128 experts and 17 billion active parameters per forward...

## OpenRouter Stub

```sh
python3 check.py --mind meta-llama-llama-4-maverick
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `meta-llama/llama-4-maverick` (canonical slug `meta-llama/llama-4-maverick-17b-128e-instruct`)
- **Modality:** `text+image->text`
- **Context Window:** `524,288` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.35 USD`, completion `1.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `meta-llama/llama-4-maverick`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'meta-llama/llama-4-maverick', "sparse-moe" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `meta-llama/llama-4-maverick`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/meta-llama/llama-4-maverick
- https://openrouter.ai/models

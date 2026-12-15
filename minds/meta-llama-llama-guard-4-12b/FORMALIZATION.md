# Meta: Llama Guard 4 12B

- **Slug:** `meta-llama-llama-guard-4-12b`
- **Model ID:** `meta-llama/llama-guard-4-12b`
- **Provider:** `meta-llama`
- **Year:** 2025
- **Pseudotype Spike:** `"guardrails"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{meta-llama/llama-guard-4-12b}`$ is the canonical model identifier;
- $`\sigma = \texttt{guardrails}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'meta-llama/llama-guard-4-12b', "guardrails" );
};
```

**Observed capability profile:** Llama Guard 4 is a Llama 4 Scout-derived multimodal pretrained model, fine-tuned for content safety classification. Similar to previous versions, it can be used to classify content in both LLM...

## OpenRouter Stub

```sh
python3 check.py --mind meta-llama-llama-guard-4-12b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `meta-llama/llama-guard-4-12b` (canonical slug `meta-llama/llama-guard-4-12b`)
- **Modality:** `text+image->text`
- **Context Window:** `163,840` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.18 USD`, completion `0.18 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `repetition_penalty`, `seed`, `stop`, `temperature`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `meta-llama/llama-guard-4-12b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'meta-llama/llama-guard-4-12b', "guardrails" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `meta-llama/llama-guard-4-12b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/meta-llama/llama-guard-4-12b
- https://openrouter.ai/models

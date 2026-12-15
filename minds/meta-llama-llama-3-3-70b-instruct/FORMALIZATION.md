# Meta: Llama 3.3 70B Instruct

- **Slug:** `meta-llama-llama-3-3-70b-instruct`
- **Model ID:** `meta-llama/llama-3.3-70b-instruct`
- **Provider:** `meta-llama`
- **Year:** 2024
- **Pseudotype Spike:** `"open-dense"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{meta-llama/llama-3.3-70b-instruct}`$ is the canonical model identifier;
- $`\sigma = \texttt{open-dense}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'meta-llama/llama-3.3-70b-instruct', "open-dense" );
};
```

**Observed capability profile:** The Meta Llama 3.3 multilingual large language model (LLM) is a pretrained and instruction tuned generative model in 70B (text in/text out). The Llama 3.3 instruction tuned text only model...

## OpenRouter Stub

```sh
python3 check.py --mind meta-llama-llama-3-3-70b-instruct
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `meta-llama/llama-3.3-70b-instruct` (canonical slug `meta-llama/llama-3.3-70b-instruct`)
- **Modality:** `text->text`
- **Context Window:** `131,072` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.59 USD`, completion `0.79 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `min_p`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `meta-llama/llama-3.3-70b-instruct`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'meta-llama/llama-3.3-70b-instruct', "open-dense" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `meta-llama/llama-3.3-70b-instruct`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/meta-llama/llama-3.3-70b-instruct
- https://openrouter.ai/models

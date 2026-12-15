# Qwen2.5 Coder 32B Instruct

- **Slug:** `qwen-qwen-2-5-coder-32b-instruct`
- **Model ID:** `qwen/qwen-2.5-coder-32b-instruct`
- **Provider:** `qwen`
- **Year:** 2024
- **Pseudotype Spike:** `"fast-coding"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{qwen/qwen-2.5-coder-32b-instruct}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-coding}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen-2.5-coder-32b-instruct', "fast-coding" );
};
```

**Observed capability profile:** Qwen2.5-Coder is the latest series of Code-Specific Qwen large language models (formerly known as CodeQwen). Qwen2.5-Coder brings the following improvements upon CodeQwen1.5: - Significantly improvements in **code generation**, **code reasoning**...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen-2-5-coder-32b-instruct
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `qwen/qwen-2.5-coder-32b-instruct` (canonical slug `qwen/qwen-2.5-coder-32b-instruct`)
- **Modality:** `text->text`
- **Context Window:** `32,768` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.66 USD`, completion `1.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `temperature`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `qwen/qwen-2.5-coder-32b-instruct`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen-2.5-coder-32b-instruct', "fast-coding" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `qwen/qwen-2.5-coder-32b-instruct`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/qwen/qwen-2.5-coder-32b-instruct
- https://openrouter.ai/models

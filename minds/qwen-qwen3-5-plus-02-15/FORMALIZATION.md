# Qwen: Qwen3.5 Plus 2026-02-15

- **Slug:** `qwen-qwen3-5-plus-02-15`
- **Model ID:** `qwen/qwen3.5-plus-02-15`
- **Provider:** `qwen`
- **Year:** 2026
- **Pseudotype Spike:** `"long-video"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{qwen/qwen3.5-plus-02-15}`$ is the canonical model identifier;
- $`\sigma = \texttt{long-video}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'qwen/qwen3.5-plus-02-15', "long-video" );
};
```

**Observed capability profile:** The Qwen3.5 native vision-language series Plus models are built on a hybrid architecture that integrates linear attention mechanisms with sparse mixture-of-experts models, achieving higher inference efficiency. In a variety of...

## OpenRouter Stub

```sh
python3 check.py --mind qwen-qwen3-5-plus-02-15
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `qwen/qwen3.5-plus-02-15` (canonical slug `qwen/qwen3.5-plus-20260216`)
- **Modality:** `text+image+video->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.26 USD`, completion `1.56 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `qwen/qwen3.5-plus-02-15`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'qwen/qwen3.5-plus-02-15', "long-video" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `qwen/qwen3.5-plus-02-15`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/qwen/qwen3.5-plus-02-15
- https://openrouter.ai/models

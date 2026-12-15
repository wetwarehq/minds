# Morph: Morph V3 Fast

- **Slug:** `morph-morph-v3-fast`
- **Model ID:** `morph/morph-v3-fast`
- **Provider:** `morph`
- **Year:** 2025
- **Pseudotype Spike:** `"fast-apply"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{morph/morph-v3-fast}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-apply}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'morph/morph-v3-fast', "fast-apply" );
};
```

**Observed capability profile:** Morph's fastest apply model for code edits. ~10,500 tokens/sec with 96% accuracy for rapid code transformations. The model requires the prompt to be in the following format: <instruction>{instruction}</instruction> <code>{initial_code}</code> <update>{edit_snippet}</update>...

## OpenRouter Stub

```sh
python3 check.py --mind morph-morph-v3-fast
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `morph/morph-v3-fast` (canonical slug `morph/morph-v3-fast`)
- **Modality:** `text->text`
- **Context Window:** `262,144` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.80 USD`, completion `1.20 USD`
- **Collapsed Variants:** `morph/morph-v3-fast:batch`
- **Supported Parameters (sample):** `logprobs`, `max_tokens`, `response_format`, `stop`, `structured_outputs`, `temperature`, `top_logprobs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `morph/morph-v3-fast`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'morph/morph-v3-fast', "fast-apply" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `morph/morph-v3-fast`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/morph/morph-v3-fast
- https://openrouter.ai/models

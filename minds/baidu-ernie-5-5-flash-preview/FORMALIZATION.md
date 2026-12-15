# Baidu: ERNIE-5.5-Flash-Preview

- **Slug:** `baidu-ernie-5-5-flash-preview`
- **Model ID:** `baidu/ernie-5.5-flash-preview`
- **Provider:** `baidu`
- **Year:** 2026
- **Pseudotype Spike:** `"fast-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{baidu/ernie-5.5-flash-preview}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'baidu/ernie-5.5-flash-preview', "fast-open" );
};
```

**Observed capability profile:** ERNIE 5.5 Flash Preview is the latest foundation model in the ERNIE family, with comprehensive improvements in coding, agentic capabilities, knowledge work, and deep research. It has 280 billion total...

## OpenRouter Stub

```sh
python3 check.py --mind baidu-ernie-5-5-flash-preview
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `baidu/ernie-5.5-flash-preview` (canonical slug `baidu/ernie-5.5-flash-preview-20261110`)
- **Modality:** `text->text`
- **Context Window:** `1,024,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.28 USD`, completion `1.13 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `baidu/ernie-5.5-flash-preview`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'baidu/ernie-5.5-flash-preview', "fast-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `baidu/ernie-5.5-flash-preview`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/baidu/ernie-5.5-flash-preview
- https://openrouter.ai/models

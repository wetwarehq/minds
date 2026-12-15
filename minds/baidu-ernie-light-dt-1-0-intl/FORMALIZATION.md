# Baidu: ERNIE-Light-DT-1.0

- **Slug:** `baidu-ernie-light-dt-1-0-intl`
- **Model ID:** `baidu/ernie-light-dt-1.0-intl`
- **Provider:** `baidu`
- **Year:** 2026
- **Pseudotype Spike:** `"general-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{baidu/ernie-light-dt-1.0-intl}`$ is the canonical model identifier;
- $`\sigma = \texttt{general-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'baidu/ernie-light-dt-1.0-intl', "general-agent" );
};
```

**Observed capability profile:** ERNIE-Light-DT-1.0 is based on open-source GLM models and includes research findings from Baidu Search's Lightning large model. It features Baidu Sparse Attention (BSA), a unique sparse attention mechanism developed by...

## OpenRouter Stub

```sh
python3 check.py --mind baidu-ernie-light-dt-1-0-intl
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `baidu/ernie-light-dt-1.0-intl` (canonical slug `baidu/ernie-light-dt-1.0-intl-20261110`)
- **Modality:** `text->text`
- **Context Window:** `1,024,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `1.13 USD`, completion `3.94 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `baidu/ernie-light-dt-1.0-intl`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'baidu/ernie-light-dt-1.0-intl', "general-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `baidu/ernie-light-dt-1.0-intl`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/baidu/ernie-light-dt-1.0-intl
- https://openrouter.ai/models

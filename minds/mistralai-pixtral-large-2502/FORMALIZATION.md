# Mistral: Pixtral Large 2502

- **Slug:** `mistralai-pixtral-large-2502`
- **Model ID:** `mistralai/pixtral-large-2502`
- **Provider:** `mistralai`
- **Year:** 2026
- **Pseudotype Spike:** `"vision-vl"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{mistralai/pixtral-large-2502}`$ is the canonical model identifier;
- $`\sigma = \texttt{vision-vl}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mistralai/pixtral-large-2502', "vision-vl" );
};
```

**Observed capability profile:** Pixtral Large 2502 is the February 2025 version of Mistral AI's large multimodal model, following Pixtral Large 2411. It accepts text and image input, including documents, charts, and natural images,...

## OpenRouter Stub

```sh
python3 check.py --mind mistralai-pixtral-large-2502
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `mistralai/pixtral-large-2502` (canonical slug `mistralai/pixtral-large-2502`)
- **Modality:** `text+image->text`
- **Context Window:** `128,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `2.00 USD`, completion `6.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `stop`, `temperature`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mistralai/pixtral-large-2502`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mistralai/pixtral-large-2502', "vision-vl" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `mistralai/pixtral-large-2502`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mistralai/pixtral-large-2502
- https://openrouter.ai/models

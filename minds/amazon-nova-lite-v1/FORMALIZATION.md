# Amazon: Nova Lite 1.0

- **Slug:** `amazon-nova-lite-v1`
- **Model ID:** `amazon/nova-lite-v1`
- **Provider:** `amazon`
- **Year:** 2024
- **Pseudotype Spike:** `"fast-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{amazon/nova-lite-v1}`$ is the canonical model identifier;
- $`\sigma = \texttt{fast-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'amazon/nova-lite-v1', "fast-agent" );
};
```

**Observed capability profile:** Amazon Nova Lite 1.0 is a very low-cost multimodal model from Amazon that focused on fast processing of image, video, and text inputs to generate text output. Amazon Nova Lite...

## OpenRouter Stub

```sh
python3 check.py --mind amazon-nova-lite-v1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `amazon/nova-lite-v1` (canonical slug `amazon/nova-lite-v1`)
- **Modality:** `text+image->text`
- **Context Window:** `300,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.06 USD`, completion `0.24 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `stop`, `temperature`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `amazon/nova-lite-v1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'amazon/nova-lite-v1', "fast-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `amazon/nova-lite-v1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/amazon/nova-lite-v1
- https://openrouter.ai/models

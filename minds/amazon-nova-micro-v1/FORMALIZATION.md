# Amazon: Nova Micro 1.0

- **Slug:** `amazon-nova-micro-v1`
- **Model ID:** `amazon/nova-micro-v1`
- **Provider:** `amazon`
- **Year:** 2024
- **Pseudotype Spike:** `"ultra-fast"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{amazon/nova-micro-v1}`$ is the canonical model identifier;
- $`\sigma = \texttt{ultra-fast}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'amazon/nova-micro-v1', "ultra-fast" );
};
```

**Observed capability profile:** Amazon Nova Micro 1.0 is a text-only model that delivers the lowest latency responses in the Amazon Nova family of models at a very low cost. With a context length...

## OpenRouter Stub

```sh
python3 check.py --mind amazon-nova-micro-v1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `amazon/nova-micro-v1` (canonical slug `amazon/nova-micro-v1`)
- **Modality:** `text->text`
- **Context Window:** `128,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.04 USD`, completion `0.14 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `stop`, `temperature`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `amazon/nova-micro-v1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'amazon/nova-micro-v1', "ultra-fast" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `amazon/nova-micro-v1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/amazon/nova-micro-v1
- https://openrouter.ai/models

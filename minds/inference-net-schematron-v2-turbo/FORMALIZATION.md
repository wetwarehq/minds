# Inference.net: Schematron V2 Turbo

- **Slug:** `inference-net-schematron-v2-turbo`
- **Model ID:** `inference-net/schematron-v2-turbo`
- **Provider:** `inference-net`
- **Year:** 2026
- **Pseudotype Spike:** `"html-json"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{inference-net/schematron-v2-turbo}`$ is the canonical model identifier;
- $`\sigma = \texttt{html-json}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'inference-net/schematron-v2-turbo', "html-json" );
};
```

**Observed capability profile:** Schematron V2 Turbo is a 3B-parameter HTML-to-JSON extraction model from Inference.net. It prioritizes throughput for high-volume extraction workloads. Extraction instructions must be supplied through a JSON schema in response_format rather...

## OpenRouter Stub

```sh
python3 check.py --mind inference-net-schematron-v2-turbo
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `inference-net/schematron-v2-turbo` (canonical slug `inference-net/schematron-v2-turbo-20260902`)
- **Modality:** `text->text`
- **Context Window:** `128,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.03 USD`, completion `0.15 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `inference-net/schematron-v2-turbo`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'inference-net/schematron-v2-turbo', "html-json" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `inference-net/schematron-v2-turbo`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/inference-net/schematron-v2-turbo
- https://openrouter.ai/models

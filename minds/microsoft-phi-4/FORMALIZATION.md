# Microsoft: Phi 4

- **Slug:** `microsoft-phi-4`
- **Model ID:** `microsoft/phi-4`
- **Provider:** `microsoft`
- **Year:** 2025
- **Pseudotype Spike:** `"edge-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{microsoft/phi-4}`$ is the canonical model identifier;
- $`\sigma = \texttt{edge-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'microsoft/phi-4', "edge-open" );
};
```

**Observed capability profile:** Microsoft Research Phi-4 is designed to perform well in complex reasoning tasks and can operate efficiently in situations with limited memory or where quick responses are needed. At 14 billion...

## OpenRouter Stub

```sh
python3 check.py --mind microsoft-phi-4
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `microsoft/phi-4` (canonical slug `microsoft/phi-4`)
- **Modality:** `text->text`
- **Context Window:** `16,384` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.07 USD`, completion `0.14 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `repetition_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `microsoft/phi-4`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'microsoft/phi-4', "edge-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `microsoft/phi-4`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/microsoft/phi-4
- https://openrouter.ai/models

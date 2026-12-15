# Cohere: Command R7B (12-2024)

- **Slug:** `cohere-command-r7b-12-2024`
- **Model ID:** `cohere/command-r7b-12-2024`
- **Provider:** `cohere`
- **Year:** 2024
- **Pseudotype Spike:** `"edge-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{cohere/command-r7b-12-2024}`$ is the canonical model identifier;
- $`\sigma = \texttt{edge-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cohere/command-r7b-12-2024', "edge-open" );
};
```

**Observed capability profile:** Command R7B (12-2024) is a small, fast update of the Command R+ model, delivered in December 2024. It excels at RAG, tool use, agents, and similar tasks requiring complex reasoning...

## OpenRouter Stub

```sh
python3 check.py --mind cohere-command-r7b-12-2024
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `cohere/command-r7b-12-2024` (canonical slug `cohere/command-r7b-12-2024`)
- **Modality:** `text->text`
- **Context Window:** `128,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.04 USD`, completion `0.15 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `max_tokens`, `presence_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cohere/command-r7b-12-2024`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cohere/command-r7b-12-2024', "edge-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `cohere/command-r7b-12-2024`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cohere/command-r7b-12-2024
- https://openrouter.ai/models

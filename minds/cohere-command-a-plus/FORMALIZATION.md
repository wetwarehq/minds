# Cohere: Command A+

- **Slug:** `cohere-command-a-plus`
- **Model ID:** `cohere/command-a-plus`
- **Provider:** `cohere`
- **Year:** 2026
- **Pseudotype Spike:** `"strict-tools"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{cohere/command-a-plus}`$ is the canonical model identifier;
- $`\sigma = \texttt{strict-tools}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'cohere/command-a-plus', "strict-tools" );
};
```

**Observed capability profile:** Command A+ is Cohere's flagship model for enterprise agentic workflows. It accepts text and image inputs with a 192K context window, supports native tool calling with strict tool schemas, structured...

## OpenRouter Stub

```sh
python3 check.py --mind cohere-command-a-plus
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `cohere/command-a-plus` (canonical slug `cohere/command-a-plus-05-2026`)
- **Modality:** `text+image->text`
- **Context Window:** `192,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.30 USD`, completion `1.50 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `max_tokens`, `presence_penalty`, `reasoning`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `cohere/command-a-plus`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'cohere/command-a-plus', "strict-tools" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `cohere/command-a-plus`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/cohere/command-a-plus
- https://openrouter.ai/models

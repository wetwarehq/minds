# Anthropic: Claude Haiku 5.5

- **Slug:** `anthropic-claude-haiku-5-5`
- **Model ID:** `anthropic/claude-haiku-5.5`
- **Provider:** `anthropic`
- **Year:** 2026
- **Pseudotype Spike:** `"subagents"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{anthropic/claude-haiku-5.5}`$ is the canonical model identifier;
- $`\sigma = \texttt{subagents}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'anthropic/claude-haiku-5.5', "subagents" );
};
```

**Observed capability profile:** Claude Haiku 5.5 is Anthropic's small, fast model for high-volume, cost-sensitive work such as summarization, subagents, and browser use. It succeeds Claude Haiku 4.5 with stronger coding, computer use, and...

## OpenRouter Stub

```sh
python3 check.py --mind anthropic-claude-haiku-5-5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `anthropic/claude-haiku-5.5` (canonical slug `anthropic/claude-haiku-5.5-20261007`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.50 USD`
- **Collapsed Variants:** `anthropic/claude-haiku-5.5:batch`
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `stop`, `structured_outputs`, `tool_choice`, `tools`, `verbosity`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `anthropic/claude-haiku-5.5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'anthropic/claude-haiku-5.5', "subagents" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `anthropic/claude-haiku-5.5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/anthropic/claude-haiku-5.5
- https://openrouter.ai/models

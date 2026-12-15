# Anthropic: Claude Mythos 5.1

- **Slug:** `anthropic-claude-mythos-5-1`
- **Model ID:** `anthropic/claude-mythos-5.1`
- **Provider:** `anthropic`
- **Year:** 2026
- **Pseudotype Spike:** `"cyber-defense"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{anthropic/claude-mythos-5.1}`$ is the canonical model identifier;
- $`\sigma = \texttt{cyber-defense}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'anthropic/claude-mythos-5.1', "cyber-defense" );
};
```

**Observed capability profile:** Claude Mythos 5.1 is the same model as Claude Fable 5.1, offered by Anthropic to organizations verified through its verification programs (such as the Cyber Verification Program) for defensive cybersecurity...

## OpenRouter Stub

```sh
python3 check.py --mind anthropic-claude-mythos-5-1
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `anthropic/claude-mythos-5.1` (canonical slug `anthropic/claude-mythos-5.1-20260901`)
- **Modality:** `text+image+file->text`
- **Context Window:** `1,000,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `10.00 USD`, completion `50.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_completion_tokens`, `max_tokens`, `reasoning`, `reasoning_effort`, `response_format`, `stop`, `structured_outputs`, `tool_choice`, `tools`, `verbosity`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `anthropic/claude-mythos-5.1`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'anthropic/claude-mythos-5.1', "cyber-defense" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `anthropic/claude-mythos-5.1`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/anthropic/claude-mythos-5.1
- https://openrouter.ai/models

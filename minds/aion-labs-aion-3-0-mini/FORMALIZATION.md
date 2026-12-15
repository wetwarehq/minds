# AionLabs: Aion-3.0-Mini

- **Slug:** `aion-labs-aion-3-0-mini`
- **Model ID:** `aion-labs/aion-3.0-mini`
- **Provider:** `aion-labs`
- **Year:** 2026
- **Pseudotype Spike:** `"roleplay"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{aion-labs/aion-3.0-mini}`$ is the canonical model identifier;
- $`\sigma = \texttt{roleplay}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'aion-labs/aion-3.0-mini', "roleplay" );
};
```

**Observed capability profile:** Aion-3.0 Mini is a multi-model roleplaying and storytelling system from AionLabs, built on the DeepSeek family of models. It uses a collaborative generation process in which multiple specialized models each...

## OpenRouter Stub

```sh
python3 check.py --mind aion-labs-aion-3-0-mini
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `aion-labs/aion-3.0-mini` (canonical slug `aion-labs/aion-3.0-mini-20260707`)
- **Modality:** `text->text`
- **Context Window:** `131,072` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.70 USD`, completion `1.40 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `response_format`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `aion-labs/aion-3.0-mini`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'aion-labs/aion-3.0-mini', "roleplay" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `aion-labs/aion-3.0-mini`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/aion-labs/aion-3.0-mini
- https://openrouter.ai/models

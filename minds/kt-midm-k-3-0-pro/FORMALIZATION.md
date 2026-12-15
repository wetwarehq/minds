# KT: Mi:dm K 3.0 Pro

- **Slug:** `kt-midm-k-3-0-pro`
- **Model ID:** `kt/midm-k-3.0-pro`
- **Provider:** `kt`
- **Year:** 2026
- **Pseudotype Spike:** `"mamba-hybrid"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{kt/midm-k-3.0-pro}`$ is the canonical model identifier;
- $`\sigma = \texttt{mamba-hybrid}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'kt/midm-k-3.0-pro', "mamba-hybrid" );
};
```

**Observed capability profile:** Mi:dm K 3.0 Pro is a Mixture-of-Experts reasoning model from KT, with 120B total and 12B active parameters. It uses a hybrid architecture that mixes Mamba, MoE and attention layers.

## OpenRouter Stub

```sh
python3 check.py --mind kt-midm-k-3-0-pro
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `kt/midm-k-3.0-pro` (canonical slug `kt/midm-k-3.0-pro`)
- **Modality:** `text->text`
- **Context Window:** `261,795` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.20 USD`, completion `0.80 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logprobs`, `max_tokens`, `presence_penalty`, `reasoning`, `repetition_penalty`, `response_format`, `structured_outputs`, `temperature`, `tool_choice`, `tools`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `kt/midm-k-3.0-pro`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'kt/midm-k-3.0-pro', "mamba-hybrid" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `kt/midm-k-3.0-pro`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/kt/midm-k-3.0-pro
- https://openrouter.ai/models

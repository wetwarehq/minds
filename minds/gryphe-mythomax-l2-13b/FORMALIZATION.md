# MythoMax 13B

- **Slug:** `gryphe-mythomax-l2-13b`
- **Model ID:** `gryphe/mythomax-l2-13b`
- **Provider:** `gryphe`
- **Year:** 2023
- **Pseudotype Spike:** `"roleplay"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{gryphe/mythomax-l2-13b}`$ is the canonical model identifier;
- $`\sigma = \texttt{roleplay}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'gryphe/mythomax-l2-13b', "roleplay" );
};
```

**Observed capability profile:** One of the highest performing and most popular fine-tunes of Llama 2 13B, with rich descriptions and roleplay. #merge

## OpenRouter Stub

```sh
python3 check.py --mind gryphe-mythomax-l2-13b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `gryphe/mythomax-l2-13b` (canonical slug `gryphe/mythomax-l2-13b`)
- **Modality:** `text->text`
- **Context Window:** `4,096` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.08 USD`, completion `0.11 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `logit_bias`, `logprobs`, `max_tokens`, `presence_penalty`, `repetition_penalty`, `seed`, `stop`, `structured_outputs`, `temperature`, `top_k`, `top_logprobs`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `gryphe/mythomax-l2-13b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'gryphe/mythomax-l2-13b', "roleplay" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `gryphe/mythomax-l2-13b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/gryphe/mythomax-l2-13b
- https://openrouter.ai/models

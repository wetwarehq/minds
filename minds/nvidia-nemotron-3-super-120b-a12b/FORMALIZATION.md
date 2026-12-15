# NVIDIA: Nemotron 3 Super

- **Slug:** `nvidia-nemotron-3-super-120b-a12b`
- **Model ID:** `nvidia/nemotron-3-super-120b-a12b`
- **Provider:** `nvidia`
- **Year:** 2026
- **Pseudotype Spike:** `"sparse-moe"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{nvidia/nemotron-3-super-120b-a12b}`$ is the canonical model identifier;
- $`\sigma = \texttt{sparse-moe}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'nvidia/nemotron-3-super-120b-a12b', "sparse-moe" );
};
```

**Observed capability profile:** NVIDIA Nemotron 3 Super is a 120B-parameter open hybrid MoE model, activating just 12B parameters for maximum compute efficiency and accuracy in complex multi-agent applications. Built on a hybrid Mamba-Transformer...

## OpenRouter Stub

```sh
python3 check.py --mind nvidia-nemotron-3-super-120b-a12b
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `nvidia/nemotron-3-super-120b-a12b` (canonical slug `nvidia/nemotron-3-super-120b-a12b-20230311`)
- **Modality:** `text->text`
- **Context Window:** `262,144` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.07 USD`, completion `0.40 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `seed`, `stop`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `nvidia/nemotron-3-super-120b-a12b`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'nvidia/nemotron-3-super-120b-a12b', "sparse-moe" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `nvidia/nemotron-3-super-120b-a12b`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/nvidia/nemotron-3-super-120b-a12b
- https://openrouter.ai/models

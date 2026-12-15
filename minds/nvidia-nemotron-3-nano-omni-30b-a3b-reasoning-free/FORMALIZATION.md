# NVIDIA: Nemotron 3 Nano Omni (free)

- **Slug:** `nvidia-nemotron-3-nano-omni-30b-a3b-reasoning-free`
- **Model ID:** `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`
- **Provider:** `nvidia`
- **Year:** 2026
- **Pseudotype Spike:** `"edge-open"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free}`$ is the canonical model identifier;
- $`\sigma = \texttt{edge-open}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+audio+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free', "edge-open" );
};
```

**Observed capability profile:** NVIDIA Nemotron™ 3 Nano Omni is a 30B-A3B open multimodal model designed to function as a perception and context sub-agent in enterprise agent systems. It accepts text, image, video, and...

## OpenRouter Stub

```sh
python3 check.py --mind nvidia-nemotron-3-nano-omni-30b-a3b-reasoning-free
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free` (canonical slug `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning-20260428`)
- **Modality:** `text+image+audio+video->text`
- **Context Window:** `256,000` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.00 USD`, completion `0.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `seed`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free', "edge-open" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/nvidia/nemotron-3-nano-omni-30b-a3b-reasoning:free
- https://openrouter.ai/models

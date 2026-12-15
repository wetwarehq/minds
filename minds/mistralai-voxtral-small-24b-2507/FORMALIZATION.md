# Mistral: Voxtral Small 24B 2507

- **Slug:** `mistralai-voxtral-small-24b-2507`
- **Model ID:** `mistralai/voxtral-small-24b-2507`
- **Provider:** `mistralai`
- **Year:** 2025
- **Pseudotype Spike:** `"audio-24b"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{mistralai/voxtral-small-24b-2507}`$ is the canonical model identifier;
- $`\sigma = \texttt{audio-24b}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+file+audio->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'mistralai/voxtral-small-24b-2507', "audio-24b" );
};
```

**Observed capability profile:** Voxtral Small is an enhancement of Mistral Small 3, incorporating state-of-the-art audio input capabilities while retaining best-in-class text performance. It excels at speech transcription, translation and audio understanding. Input audio...

## OpenRouter Stub

```sh
python3 check.py --mind mistralai-voxtral-small-24b-2507
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `mistralai/voxtral-small-24b-2507` (canonical slug `mistralai/voxtral-small-24b-2507`)
- **Modality:** `text+file+audio->text`
- **Context Window:** `32,768` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.10 USD`, completion `0.30 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `max_tokens`, `presence_penalty`, `response_format`, `seed`, `stop`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `mistralai/voxtral-small-24b-2507`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'mistralai/voxtral-small-24b-2507', "audio-24b" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `mistralai/voxtral-small-24b-2507`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/mistralai/voxtral-small-24b-2507
- https://openrouter.ai/models

# Meta: Muse Wonder

- **Slug:** `meta-muse-wonder`
- **Model ID:** `meta/muse-wonder`
- **Provider:** `meta`
- **Year:** 2026
- **Pseudotype Spike:** `"omni-reasoning"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{meta/muse-wonder}`$ is the canonical model identifier;
- $`\sigma = \texttt{omni-reasoning}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text+image+file+audio+video->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'meta/muse-wonder', "omni-reasoning" );
};
```

**Observed capability profile:** Muse Wonder is a frontier reasoning model from Meta, designed for complex personal and professional agentic tasks. It accepts text, images, video, audio, and PDF documents and returns text, with...

## OpenRouter Stub

```sh
python3 check.py --mind meta-muse-wonder
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `meta/muse-wonder` (canonical slug `meta/muse-wonder-20261012`)
- **Modality:** `text+image+file+audio+video->text`
- **Context Window:** `1,048,576` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `4.00 USD`, completion `20.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `include_reasoning`, `max_tokens`, `reasoning`, `reasoning_effort`, `repetition_penalty`, `response_format`, `seed`, `structured_outputs`, `temperature`, `tool_choice`, `tools`, `top_k`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `meta/muse-wonder`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'meta/muse-wonder', "omni-reasoning" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `meta/muse-wonder`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/meta/muse-wonder
- https://openrouter.ai/models

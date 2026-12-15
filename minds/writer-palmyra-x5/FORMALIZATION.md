# Writer: Palmyra X5

- **Slug:** `writer-palmyra-x5`
- **Model ID:** `writer/palmyra-x5`
- **Provider:** `writer`
- **Year:** 2026
- **Pseudotype Spike:** `"general-agent"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{writer/palmyra-x5}`$ is the canonical model identifier;
- $`\sigma = \texttt{general-agent}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'writer/palmyra-x5', "general-agent" );
};
```

**Observed capability profile:** Palmyra X5 is Writer's most advanced model, purpose-built for building and scaling AI agents across the enterprise. It delivers industry-leading speed and efficiency on context windows up to 1 million...

## OpenRouter Stub

```sh
python3 check.py --mind writer-palmyra-x5
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `writer/palmyra-x5` (canonical slug `writer/palmyra-x5-20250428`)
- **Modality:** `text->text`
- **Context Window:** `1,040,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.60 USD`, completion `6.00 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `stop`, `temperature`, `top_k`, `top_p`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `writer/palmyra-x5`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'writer/palmyra-x5', "general-agent" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `writer/palmyra-x5`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/writer/palmyra-x5
- https://openrouter.ai/models

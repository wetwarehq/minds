# Relace: Relace Apply 3

- **Slug:** `relace-relace-apply-3`
- **Model ID:** `relace/relace-apply-3`
- **Provider:** `relace`
- **Year:** 2025
- **Pseudotype Spike:** `"code-merge"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{relace/relace-apply-3}`$ is the canonical model identifier;
- $`\sigma = \texttt{code-merge}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'relace/relace-apply-3', "code-merge" );
};
```

**Observed capability profile:** Relace Apply 3 is a specialized code-patching LLM that merges AI-suggested edits straight into your source files. It can apply updates from GPT-4o, Claude, and others into your files at...

## OpenRouter Stub

```sh
python3 check.py --mind relace-relace-apply-3
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `relace/relace-apply-3` (canonical slug `relace/relace-apply-3`)
- **Modality:** `text->text`
- **Context Window:** `256,000` tokens
- **Weights:** `closed / hosted`
- **Pricing (per 1M tokens):** prompt `0.85 USD`, completion `1.25 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `max_tokens`, `seed`, `stop`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `relace/relace-apply-3`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'relace/relace-apply-3', "code-merge" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `relace/relace-apply-3`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/relace/relace-apply-3
- https://openrouter.ai/models

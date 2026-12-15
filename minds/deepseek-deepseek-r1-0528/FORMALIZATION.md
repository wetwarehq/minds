# DeepSeek: R1 0528

- **Slug:** `deepseek-deepseek-r1-0528`
- **Model ID:** `deepseek/deepseek-r1-0528`
- **Provider:** `deepseek`
- **Year:** 2025
- **Pseudotype Spike:** `"open-reasoning"`
- **Formalization Tier:** `bounded`
- **DSM-VI-AI Shards:** None committed yet (behavioral polygraph pending)

## Formal Definition

A pseudotyped artificial mind is formalized as a 4-tuple:

```math
\mathcal{M} = \langle \text{id}, \sigma, \Phi_{\text{OR}}, \Psi_{\text{DSM}} \rangle
```

where:
- $`\text{id} = \texttt{deepseek/deepseek-r1-0528}`$ is the canonical model identifier;
- $`\sigma = \texttt{open-reasoning}`$ is its capability pseudotype spike across the jagged intelligence frontier;
- $`\Phi_{\text{OR}}`$ is the typed `%OpenRouter.stub` interface mapping prompts over modality `text->text` to `/api/v1/chat/completions`;
- $`\Psi_{\text{DSM}}`$ is the empirical DSM-VI-AI behavioral shard set ($`|\Psi_{\text{DSM}}| = 0`$).

In canonical `FORM ( model, spike )` notation:

```text
FORM ( model, spike ) {
  (   'deepseek/deepseek-r1-0528', "open-reasoning" );
};
```

**Observed capability profile:** May 28th update to the original DeepSeek R1 Performance on par with OpenAI o1, but open-sourced and with fully open reasoning tokens. It's 671B parameters in size, with 37B active...

## OpenRouter Stub

```sh
python3 check.py --mind deepseek-deepseek-r1-0528
```

- **Endpoint:** `POST https://openrouter.ai/api/v1/chat/completions`
- **Model ID:** `deepseek/deepseek-r1-0528` (canonical slug `deepseek/deepseek-r1-0528`)
- **Modality:** `text->text`
- **Context Window:** `163,840` tokens
- **Weights:** `open-weight`
- **Pricing (per 1M tokens):** prompt `0.50 USD`, completion `2.15 USD`
- **Collapsed Variants:** None
- **Supported Parameters (sample):** `frequency_penalty`, `include_reasoning`, `logit_bias`, `logprobs`, `max_tokens`, `min_p`, `presence_penalty`, `reasoning`, `repetition_penalty`, `response_format`, `seed`, `stop`

## Faithfulness Boundary

Offline `%OpenRouter.stub` and catalog metadata (`2026-12-14`) execute deterministically without network I/O. Live inference requires `OPENROUTER_API_KEY`, and behavioral DSM-VI-AI polygraph shards have not yet been collected for `deepseek/deepseek-r1-0528`.

## Executable Witness

`mind.py` runs `selftest()` with zero third-party dependencies:
1. Validates `SPEC` (`MindSpec`) and `OPENROUTER_STUB` against `common/protocol.py`.
2. Verifies canonical `FORM` rendering: `(   'deepseek/deepseek-r1-0528', "open-reasoning" );`.
3. Builds a schema-valid offline `POST https://openrouter.ai/api/v1/chat/completions` request stub for `deepseek/deepseek-r1-0528`.
4. Asserts `OPENROUTER_STUB.invoke_live(..., api_key='')` raises `NonExecutableBoundaryError`.

## References

- https://openrouter.ai/deepseek/deepseek-r1-0528
- https://openrouter.ai/models

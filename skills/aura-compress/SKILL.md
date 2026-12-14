---
name: aura-compress
description: Compress HTML, JSON, or CSV context for RAG and AI-agent workflows with deterministic integrity checks. Use when reversible JSON compression, token reduction, or compact context preparation is needed; do not use for binary, image, audio, video, or lossily preserved content.
metadata:
  product: AURA COMPRESS
  production-build: "0.5.10"
  publisher: CR YAPIM
---

# AURA COMPRESS

Use the public Apify Actor `aura-tools/aura-compress` when an agent needs
deterministic context compression for HTML, JSON, or CSV before an LLM call.
Use AURA PACK V1 only for supported JSON object arrays and only after comparing
its effective token count with the standard compact JSON baseline.

## Do not use when

- The input is PDF, image, audio, video, binary, or another unsupported format.
- Exact preservation is required but a lossy/aggressive mode is requested.
- The customer has not accepted Apify input/output storage and retention terms.
- A new dataset's savings have not been measured.
- The task would require an unbounded Actor charge or an unverified credential.

## Discover the Actor

Use the official Apify MCP server:

```json
{
  "url": "https://mcp.apify.com?tools=search-actors,fetch-actor-details"
}
```

For direct lookup, call `fetch-actor-details` with:

```json
{
  "actor": "aura-tools/aura-compress",
  "output": {
    "description": true,
    "pricing": true,
    "inputSchema": true,
    "outputSchema": true,
    "readme": true
  }
}
```

Production build `0.5.10` has a declared default-dataset output schema. Do
not invent fields if a client returns a different schema; re-fetch the Actor
details and follow the live contract.

## Authorized invocation

Invocation requires the customer's authorized Apify MCP/OAuth connection or
customer-owned API credential. Never request, paste, store, or print a token.
Confirm the discovered tool name with `tools/list`. Put run limits in the MCP
call options, not in document content, and always set a finite customer-owned
`maxTotalChargeUsd`.

Synthetic input shape:

```json
{
  "schema_version": "aura.gateway.v1",
  "documents": [
    {
      "document_id": "synthetic-catalog-001",
      "input_format": "json",
      "content": "{\"products\":[{\"id\":\"p-1\",\"name\":\"İstanbul çayı\",\"stock\":true}]}"
    }
  ],
  "tokenizer_name": "cl100k_base",
  "use_aura_pack": true
}
```

## Result contract

The default dataset item contains:

- `schema_version`
- `results[]` with `document_id`, `input_format`, `output_format`,
  `compressed_content`, and `metadata`
- `billing` delivery-stage status

`metadata` includes original and compact-baseline token counts, selected and
effective token counts, format explanation overhead, incremental savings,
`tokenizer_name`, `integrity_status`, warnings, and informational billing
eligibility. Accept a result only when delivery succeeded and
`integrity_status` is `verified`.

The final content-free billing receipt is stored separately under the
`BILLING_RESULT` key in the run's default key-value store after delivery. It is
not the compressed payload and must not be inferred from the dataset's pending
delivery status.

## Commercial interpretation

The configured service event is `compress-success` at `$0.001` per qualifying
delivered document. The separate `apify-actor-start` event is `$0.00005` at
the verified default memory. A document is not eligible when processing,
delivery, integrity, duplicate protection, spending limits, or the fixed 20%
incremental-savings threshold fails.

Customer-declared token prices are optional, unverified estimates. Never
guarantee monetary savings. Token counts are exact only for the selected
offline-cached `cl100k_base` encoding and must not be relabeled as Claude,
Llama, or DeepSeek counts.

## Local alternative

For zero-cost development, use the local REST gateway described by
`../../openapi.json` from the repository root. It targets localhost and is not
the public Apify API. Local examples do not prove a cloud invocation or billing
behavior.

Official product links:

- Apify: https://apify.com/aura-tools/aura-compress
- CR YAPIM: https://cryapim.com/aura-tools/aura-compress
- Agent kit: https://github.com/CaelinusAl/aura-compress-agent-kit

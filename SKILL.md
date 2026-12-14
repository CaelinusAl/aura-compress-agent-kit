# AURA COMPRESS Agent Skill

## When to use

Use AURA COMPRESS for deterministic, integrity-checked compression of HTML,
JSON or CSV before placing content into an LLM context. Use AURA PACK V1 only
for supported repetitive JSON object arrays after comparing its effective token
count with standard compact JSON.

## When not to use

Do not use it as PDF, image, audio, video or general binary compression. Do not
use lossy modes when exact preservation is required. Do not process sensitive
content unless the customer accepts Apify storage and retention terms. Do not
assume savings for a new dataset or a different tokenizer.

## Discovery through Apify MCP

Unauthenticated discovery:

~~~json
{
  "url": "https://mcp.apify.com?tools=search-actors,fetch-actor-details"
}
~~~

Call search-actors for organic discovery. For a known product, call
fetch-actor-details with the exact Actor name:

~~~json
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
~~~

Observed discovery confirms direct details, but the Actor did not appear in the
first ten results of the tested intent queries. The observed MCP response also
returned an empty declared output schema; agents must not invent output fields.

## Authorized invocation

Invocation is not performed by this skill. A customer or owner must configure
the official Apify MCP server with OAuth or an authorized Bearer token. When a
client supports selecting a specific Actor, the illustrative URL is:

~~~text
https://mcp.apify.com?tools=aura-tools/aura-compress
~~~

Confirm the discovered tool name with tools/list. Do not assume a tool name.
Every invocation must provide a customer-controlled finite maxTotalChargeUsd
in the MCP Actor call options. Do not expose or request credentials in chat.

Synthetic request shape:

~~~json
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
~~~

## Result handling

Accept a result only when integrity_status is verified, the output is
delivered, the document ID is not a duplicate, effective selected tokens
include format explanation overhead exactly once, and incremental savings
versus compact JSON meet the commercial threshold when eligibility is required.

The fixed service charge is $0.001 per qualifying successfully delivered
document. Actor Start is separate at $0.00005. These charges are not proof of
customer monetary savings.

## Token interpretation

Use cl100k_base counts as exact only for that encoding. Do not relabel them as
Claude, Llama or DeepSeek counts. Compute:

~~~text
incremental savings = compact JSON tokens - effective selected tokens
~~~

If the selected representation is larger, preserve the original or compact
fallback according to the runtime response. Never hide a negative result.

## Offline and local alternative

For development, use the local REST gateway and openapi.json. It performs no
paid Actor run and requires no cloud credential.

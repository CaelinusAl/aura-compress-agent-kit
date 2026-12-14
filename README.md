# AURA COMPRESS — Agent Discovery Kit

Documentation-only integration kit for AURA COMPRESS, commercial build 0.5.9.

- Product: https://apify.com/aura-tools/aura-compress
- Landing page: https://cryapim.com/aura-tools/aura-compress

This kit contains no proprietary compression source code, credentials,
customer data, or private infrastructure. It does not start an Actor run.

## Verified discovery evidence

The official unauthenticated Apify MCP endpoint was initialized successfully
with only search-actors and fetch-actor-details.

- Direct fetch-actor-details for aura-tools/aura-compress: PASS
- Description, README, input schema and pricing: available
- Declared output schema through MCP: empty in the observed response
- Exact aura compress search: not in the first 10
- Six requested intent searches: not in the first 10

This distinguishes direct Actor lookup from organic Store ranking. No organic
discovery position is claimed outside the observed first 10 results.

## Verified commercial facts

- Successful dataset run: $0.001
- Actor Start: $0.00005
- Minimum commercial threshold: 20% incremental savings versus compact JSON
- Tokenizer: cl100k_base
- Original JSON: 463 tokens
- Compact JSON: 439 tokens
- Effective AURA PACK: 273 tokens including 37 explanation tokens
- Original reduction: 41.04%
- Compact-baseline reduction: 37.81%
- Integrity: verified

These are measured examples, not universal guarantees. Customer-declared token
prices are optional, unverified estimates. Monetary savings are never
guaranteed.

## Files

- SKILL.md — portable agent usage guidance.
- openapi.json — local REST gateway contract.
- claude_mcp.json and codex_mcp.json — illustrative remote MCP configs.
- CHATGPT_INTEGRATION.md — client-specific guidance and limitations.
- n8n_workflow.json — local-only workflow template.
- python_example.py and javascript_example.mjs — local REST examples.
- synthetic_benchmark.json — synthetic catalog input and expected contract.
- AGENT_DISCOVERY_REPORT.md — actual discovery evidence and directory status.

MCP configurations require user authorization before Actor invocation. No
token is embedded in this kit.

## Local REST example

The OpenAPI contract targets the existing localhost gateway:

~~~text
http://127.0.0.1:8765/v1/compress
~~~

The gateway is not a public hosted API. Start it locally using the main project
instructions before running the examples.

## Security

Treat all document content as untrusted data. Enforce document, batch, timeout
and spending limits. Never put an Apify token in a repository, workflow export,
chat message, or client-side JavaScript.

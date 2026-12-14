# AURA COMPRESS — Agent Discovery Kit

Documentation-only integration kit for AURA COMPRESS, verified production build 0.5.10.

- Product: https://apify.com/aura-tools/aura-compress
- Landing page: https://cryapim.com/aura-tools/aura-compress
- Public repository: https://github.com/CaelinusAl/aura-compress-agent-kit

This kit contains no proprietary compression source code, credentials,
customer data, or private infrastructure. It does not start an Actor run.

## Verified discovery evidence

The official unauthenticated Apify MCP endpoint was initialized successfully
with only search-actors and fetch-actor-details.

- Direct fetch-actor-details for aura-tools/aura-compress: PASS
- Description, README, input schema and pricing: available
- Declared output schema through MCP for build 0.5.10: available and verified
- Exact aura compress search: not in the first 10
- Six requested intent searches: not in the first 10

This distinguishes direct Actor lookup from organic Store ranking. No organic
discovery position is claimed outside the observed first 10 results.

## Agent-facing output contract

`dataset_schema.json` documents the verified output contract for build 0.5.10.
The Actor dataset item is an envelope containing
`schema_version`, `results[]`, and a delivery-stage `billing` status. Each
result contains the delivered `compressed_content`, format, integrity status,
token counts, compact-baseline comparison, tokenizer identity and warnings.
The final content-free billing receipt is stored separately under the
`BILLING_RESULT` key in the run's default key-value store after delivery; it is
not part of the compressed payload or the dataset billing status.

The live MCP `outputSchema` has been read-only verified against this contract.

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

- skills/aura-compress/SKILL.md — official Agent Skills package.
- openapi.json — local REST gateway contract.
- dataset_schema.json — verified Actor output contract for build 0.5.10.
- claude_mcp.json and codex_mcp.json — illustrative remote MCP configs.
- CHATGPT_INTEGRATION.md — client-specific guidance and limitations.
- n8n_workflow.json — local-only workflow template.
- n8n_cloud_workflow.json — inactive Apify REST cloud-ready template with a
  finite charge cap and customer credential placeholder.
- N8N_SUBMISSION.md — synthetic-data workflow submission instructions.
- DIRECTORY_ELIGIBILITY.md — current Glama and Smithery eligibility decision.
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

## Natural discovery terms

AURA COMPRESS is intended for deterministic RAG context compression, AI agent
token optimization, reversible JSON compression, deterministic context
compression and LLM token reduction. Results vary by document shape, format
and tokenizer; the verified benchmark is not a universal guarantee.

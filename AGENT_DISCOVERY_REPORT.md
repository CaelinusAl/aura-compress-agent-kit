# Agent Discovery Report

Date: 2026-12-14

## Real Apify MCP test

Endpoint:

~~~text
https://mcp.apify.com?tools=search-actors,fetch-actor-details
~~~

The endpoint initialized without an API token. tools/list returned the two
requested read-only tools. No Actor run, dataset read, billing operation or
credentialed call was performed.

Direct fetch-actor-details for aura-tools/aura-compress returned the Actor URL,
description, README, input schema and pricing. The required input field is
documents. The declared output schema was initially empty before the metadata
release. After the owner-approved build 0.5.10, read-only MCP discovery with
`outputSchema` enabled returned the declared dataset schema, including the
`schema_version`, `results`, `billing`, `compressed_content`, integrity and
token-metric fields documented in this repository.

## Organic search results

All searches returned 10 results and AURA COMPRESS was absent from the first 10:

| Query | Position |
|---|---:|
| aura compress | Not in first 10 |
| AI token optimizer | Not in first 10 |
| RAG context compression | Not in first 10 |
| Reversible JSON compression | Not in first 10 |
| Reduce LLM token usage | Not in first 10 |
| Deterministic data compression | Not in first 10 |
| AI agent context optimization | Not in first 10 |

This is a measured snapshot, not a permanent ranking claim.

## Integration status

- Apify MCP discovery: VERIFIED
- Direct Actor details and output schema: VERIFIED for build 0.5.10
- MCP Actor invocation: NOT RUN
- Local REST examples: PREPARED, not executed in this task
- ChatGPT, Claude and Codex connectors: UNVERIFIED
- n8n workflows: local and cloud-ready templates prepared, not executed or submitted

## Directory eligibility at the time of the discovery test

| Directory | Status | Reason |
|---|---|---|
| Official MCP Registry | NOT READY | No owner-controlled public MCP server or public package is published in this task. |
| Glama | NOT ELIGIBLE | The selected Apify MCP endpoint is shared Apify infrastructure, not AURA-owned. |
| n8n templates | KIT READY | Submission requires creator account, testing and Creator Dashboard review. |
| Public GitHub docs repository | PUBLISHED | Repository URL is listed in the repository README. |
| Smithery | NOT ELIGIBLE | Deprecated connection services are not used; no independent MCP server exists. |
| Other directories | UNVERIFIED | No submission or listing was performed. |

The local MCP server must not be represented as a public MCP server. The
Apify hosted MCP endpoint is Apify infrastructure, not an owner-controlled
AURA endpoint.

## Commercial safeguards

The kit preserves the fixed $0.001 qualifying-document price, $0.00005 Actor
Start price, delivery-before-billing wording, idempotency guidance, finite
charge caps, and the distinction between declared token prices and verified
savings. No savings guarantee is made.

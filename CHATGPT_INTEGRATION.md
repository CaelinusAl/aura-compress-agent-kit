# ChatGPT Integration — Documentation Only

If the ChatGPT account and workspace support remote MCP connectors, add:

~~~text
https://mcp.apify.com?tools=aura-tools/aura-compress
~~~

Use the client connector authorization flow. Do not paste an Apify token into
chat or store it in this repository. Confirm the discovered tool name and
schema before invocation.

Current status:

- Apify MCP discovery: verified read-only.
- AURA COMPRESS invocation through a client-specific connector: not run.
- ChatGPT connector availability and billing behavior: account-dependent and
  unverified here.
- No claim is made that ChatGPT understands AURA PACK semantically without
  evaluation.

For zero-cost local testing, use openapi.json against the localhost gateway.

# n8n Distribution and Submission Notes

## Template status

`n8n_workflow.json` is a safe, inactive, synthetic-data workflow for local
validation against the AURA COMPRESS gateway at
`http://127.0.0.1:8765/v1/compress`. It does not contain a credential and does
not start a paid Actor run.

The workflow is submission-ready as documentation, but it has not been
submitted to the n8n template review process. n8n Creator Dashboard review and
account eligibility remain owner-controlled steps.

`n8n_cloud_workflow.json` is a separate inactive cloud-ready template. It uses
the official Apify Actor REST API, a customer-owned n8n header credential, a
finite `$0.05` `maxTotalChargeUsd` cap, synthetic input, read-only dataset and
`BILLING_RESULT` retrieval, and an output-contract validation node. It has not
been executed.

## Before an authorized cloud adaptation

1. Duplicate the workflow rather than changing the published synthetic example.
2. Replace the local URL only with the official Apify Actor API or an
   authorized Apify MCP connection.
3. Configure an n8n credential owned by the customer. Never put an Apify token
   in the workflow JSON, node parameters, screenshots or chat.
4. Keep the workflow inactive until the customer explicitly authorizes a run,
   confirms the fixed service price of `$0.001` per qualifying delivered
   document, and sets a finite `maxTotalChargeUsd` run limit.
5. Preserve synthetic input for screenshots and template review. Customer data
   must be supplied only at execution time.
6. Check the returned `integrity_status`, effective token count,
   incremental savings versus compact JSON and billing receipt status before
   using the result downstream.
7. Treat `live_execution_verified: false` in the cloud template verifier as the
   default until a separately authorized customer run is validated.

## Commercial disclosure

The Actor also lists the separate `apify-actor-start` charge of `$0.00005` per
cloud run. Customer-declared token prices are optional unverified estimates;
the workflow must not promise monetary savings. A dry-run or documentation
example is not a financial transaction.

## Submission checklist

- [ ] Synthetic data only in the exported template.
- [ ] No token, cookie, customer payload or private URL embedded.
- [ ] Official Actor link: https://apify.com/aura-tools/aura-compress
- [ ] Product page: https://cryapim.com/aura-tools/aura-compress
- [ ] Price and startup-charge disclosure visible in template documentation.
- [ ] Explicit customer authorization and finite run limit documented.
- [ ] Template tested with a customer-owned n8n credential before submission.
- [ ] Owner submits through the n8n Creator Dashboard; no submission was made
      by this release.

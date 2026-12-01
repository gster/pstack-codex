---
name: make-bot-ui
description: "Build a local UI for an authorized, authenticated webhook and verify receipt of a test action."
---

# Build a UI for a webhook

Identify the user's existing webhook, the action it accepts, and its actual authentication contract. If the user wants to provision an endpoint, establish that their provider supports authenticated inbound webhooks and that they authorized creating one. A scheduled Codex automation alone does not provide an inbound HTTP endpoint.

Serve the form and a small authenticated backend on loopback by default. Validate form actions against the agreed schema, keep the provider credential in the backend's secret store, and relay only the fields needed for the selected action. Return a request identifier or bounded success/error status. Disable repeat submission while a request is pending. For sharing beyond this computer, confirm the intended audience and use the operator's authenticated network or hosting service.

Use a harmless test action and confirm receipt at the destination. Report the tested URL, access requirements and whether downstream processing completed. If there is no usable endpoint, finish with a local stub only when the user wants a prototype and label it accordingly.

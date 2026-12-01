---
name: setup-pstack
description: "Configure or inspect Codex per-role pstack models, reasoning levels and review panels, or open the optional Benny setup guide."
---

# Configure pstack models

List roles with `node <this skill>/scripts/models.mjs roles`. Read the current seats with `get ROLE` before proposing a change. These preferences belong to the current Codex user. Reading defaults needs no setup. For Benny setup, use [the separate automation setup guide](../../automations/benny/CODEX.md).

Ask which workflows and seats the operator wants to configure and whether to inherit the parent or use specific models and reasoning levels. Use the model inventory actually advertised by the host. A preference can only be dispatched when the host supports that override. Offer available levels per model when the user requests a budget. Preserve every role the operator did not select.

Once asked to save, run `node <this skill>/scripts/models.mjs set ROLE JSON_ARRAY` with one shell argument containing the array, for example `'["inherit","inherit"]'` for two reviewers. An explicit seat is an object with `model` and optional `effort`. Use the exact offered values. Single-worker roles take one seat. `interrogate-reviewers`, `arena-runners` and `arena-cross-judges` take ordered lists. Read each changed role back and report its settings. Configuration lives under `$CODEX_HOME/pstack/models/` or `~/.codex/pstack/models/`. The installed plugin and the user's agent profiles are never edited.

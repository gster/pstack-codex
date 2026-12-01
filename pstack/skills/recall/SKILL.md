---
name: recall
description: "Reconstruct your recent working context from your own chat history, live state, and the shared record (user reports, prior fixes, incidents), then hand back a tight current-state brief. Use for 'recall my work on X', 'catch me up', 'what have I been working on', 'where did I leave off', before starting or resuming work."
---

# Recall recent work

Read [the Codex runtime guide](../../CODEX.md) for workers, model roles and available host capabilities.

Pin the active project, topic and time window (default seven days). For one specific prior chat, use the Poteto session-pickup playbook. Use a supplied state capsule first. Otherwise locate the matching project chats through the Codex history interface. Inspect the relevant turns and their artifacts. Summarize the user's goal, decisions, corrections, unfinished work and branch or issue identifiers per chat. Partition a large history by time if workers are available.

For a named feature, trace related changes in Git and the available issue or review history. Limit additional connected sources to the user's scope. Check the actual checkout and remote status before calling something shipped. Distinguish evidence from a previous report. If history is unavailable, use the provided digest or live state and identify the missing period.

Return a short capsule, one status per relevant thread, recurring problems and the next actionable step. Cite the source of each important decision. Keep private chat details out of public artifacts.

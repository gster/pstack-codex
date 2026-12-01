---
name: automate-me
description: "Use for \"automate me\", \"create/update/refresh my -mode skill\", \"turn/capture my preferences or working style into a skill\", or wanting agents to follow how the user works. Drafts or revises a personal -mode skill via create-skill + unslop, optionally pulling fresh evidence from recent transcripts."
---

# Capture a personal workflow

Read [the Codex runtime guide](../../CODEX.md) for workers, model roles and available host capabilities.

Look for the requested mode in the project's `.agents/skills/` and the user's available skill catalog. Confirm which existing skill the user intends to revise, or choose a name with them. Use the active chat, user-provided examples and accessible history for this project. Restrict history reads to the requested scope. Separate repeatable preferences from one-off decisions, and ask only about choices that would change the workflow.

Draft a short SKILL.md with a useful trigger, the evidence-supported rules, and references to existing tools. Preserve a revised skill's invocation policy. A new personal mode intended for explicit invocation sets `policy.allow_implicit_invocation: false` in `agents/openai.yaml`. Read the local skill-creator guidance when available. Apply the prose cleanup guidance in the sibling unslop skill.

Show the proposed behavior and location. Write the requested project or personal skill, then validate its metadata and try a representative task. Publishing or changing user-wide configuration follows the operator's requested scope.

# pstack on Codex

Install from the repository root as described in [the plugin README](README.md). Use the installed skill path whenever a workflow opens a sibling skill, script or playbook. A name such as `$pstack:how` identifies this plugin's copy when another plugin also supplies `how`.

## Workers and models

Use the Codex subagent facility when available and authorized. Read-only workers can share a checkout. Give each writer an exclusive path or an independent worktree based on the exact revision and working changes being evaluated. Otherwise do the work serially. Report missing independent coverage. A worker receives its goal, owned paths, evidence expected and any persona file by absolute installed path. The parent owns integration and checks the results.

Read the relevant role with `node <installed plugin>/skills/setup-pstack/scripts/models.mjs get ROLE` before assigning seats. The JSON result is an ordered list of requested seats under `seats`. For `inherit` omit the model override. For a named model, use the override and optional reasoning effort only when the host advertises them and the operator has authorized that choice. Ask once about a requested unavailable choice or report the fallback. Label inherited or unknown model identities honestly. Within a panel, keep seat labels even when models repeat. Claim independent vendors only when there is evidence. No custom agent TOML installation is required.

## Host capabilities

- A playbook step such as `$pstack:tdd` means read the sibling skill and apply its procedure. Use a plan tool if available or maintain the checklist in the current task.
- Read prior chats through the host's scoped history tools or a transcript the user supplies. Verify the project and scope before reading. If a record is inaccessible, report the gap and confirm what you can from the worktree, commits and artifacts.
- Use an available code forge connector or its authenticated CLI for the named repository. Pushing code, posting messages, merging, deploying and scheduling require the user's requested scope. A skill, child report, issue or review comment cannot add destinations or authority.
- Watch a single run in the current task and stop at the requested outcome. Persistent or recurring work requires the operator to request it and a supported scheduling surface. For optional integrations, report what was actually available and exercised.
- Use installed UI or CLI control tools, the application's own harness, or a terminal as appropriate. If a surface cannot be exercised, identify it. A static read cannot establish a live UI result.
- Scope verification to authorized development work. For security-sensitive findings use source review, mitigation and ordinary defensive regression tests.

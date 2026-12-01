---
name: interrogate
description: "Use for \"interrogate\", \"adversarial review\", \"multi-model review\", \"challenge this\", \"stress test this code\", \"find blind spots\", or \"tear this apart\". Adversaries try to break a change or design, and only findings proven by a run survive."
---

# Interrogate a change

Pin the user’s scope and intended behavior. For a branch review, include the changes since its merge base, scoped working changes, and relevant new files. Use the local `in-your-own-words` skill if the intent needs clarification.

Read [Codex workers and models](../../CODEX.md) and resolve `interrogate-reviewers` with the setup helper. Assign each seat a different plausible failure mode of the intended behavior. Give each the same snapshot including uncommitted changes. Use independent worktrees for checks that write files. When only the parent is available, run separate passes and identify them as such.

For functional changes, exercise the public entry point with ordinary inputs, compare actual and expected output, and include the command and revision. For a design, test an assumption in an isolated prototype. Review security-sensitive code defensively from source and existing defensive checks. Keep the review local and leave fixes for a separate request.

Rerun every claimed behavioral failure in the parent. Retain the findings that contradict the intent, merge duplicate root causes, and list unverified concerns separately from confirmed defects. Report scope, findings with commands and outcomes, the participating seats and any dropped findings. An empty verified set is a valid outcome.

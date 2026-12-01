# pstack for Codex

A Codex port of Lauren Tan's [pstack for Cursor](https://github.com/cursor/plugins/tree/eb55343ae3a4756eb49fee9367d1e870992414b4/pstack). This version follows upstream 0.15.50 and ships its 59 top-level skills, 22 Poteto playbooks, TLA+/TLC and Lean 4 statechart tools, and the Bun-based GitHub PR watcher. The original [MIT license](LICENSE) is included.

## Install

```sh
codex plugin marketplace add gster/pstack-codex --ref codex
codex plugin add pstack@pstack-codex
codex plugin list --json
```

Start a fresh Codex task. Try `$pstack:how trace the save path from the form to the database`, `$pstack:interrogate review the current diff` or `$pstack:poteto-mode investigate this failing test`. Use the namespaced form to disambiguate other installed skills. The original invocation policy is preserved: 58 workflows require explicit invocation, and the setup skill can also be selected for matching configuration requests.

## Workflows

- [Poteto Mode](skills/poteto-mode/SKILL.md) routes work to [22 playbooks](skills/poteto-mode/playbooks). Its [worker brief](skills/poteto-mode/worker.md) and the [two portable personas](agents) ship inside the plugin.
- [Setup](skills/setup-pstack/SKILL.md) configures model seats. [Interrogate](skills/interrogate/SKILL.md), [Arena](skills/arena/SKILL.md) and [Swarm](skills/swarm/SKILL.md) read the same preferences. Defaults allow the parent model to run multiple passes. A cross-provider panel needs explicit, available models.
- [Reframe](skills/reframe/SKILL.md) maps a vague description to expert terms. [Statechart](skills/statechart/SKILL.md) checks a TLA+ model or diagrams a Lean 4 proof. Its skill lists optional toolchain downloads and offline paths. Use the user-approved local toolchain before requesting an install.
- [Benny](automations/benny/CODEX.md) ships manual triage and reproduction procedures. Its optional recurring jobs need operator-provided connectors, durable state and scheduling.
- [Runtime mapping](CODEX.md) explains worker isolation, scoped history, external writes and task lifecycle. The plugin installs no hooks and writes no model profiles on installation. Invoke Poteto in each new task.

## Update and remove

```sh
codex plugin marketplace upgrade pstack-codex
codex plugin remove pstack@pstack-codex
codex plugin add pstack@pstack-codex
```

For removal, run the remove command and then `codex plugin marketplace remove pstack-codex`. Model preferences explicitly saved by setup live in your Codex home under `pstack/models/`.

## Maintaining the fork

The `codex` branch adapts `pstack/` in place. Its initial parent is Cursor commit `43fc4fd50d73f4f32cca95cf8563a4c7b24b80c9`. To refresh, merge the desired `cursor/plugins` revision into a review branch, resolve the host-specific files and run `python3 scripts/test-pstack-codex.py` from the repository root. It exercises a clean installation and the live skill index. The Cursor and Claude packaging trees are upstream material; the Codex marketplace publishes only `pstack/`.

# pstack for Codex

Install the pstack engineering workflows, including Poteto Mode, Interrogate, Reframe and Statechart, into Codex:

```sh
codex plugin marketplace add gster/pstack-codex --ref codex
codex plugin add pstack@pstack-codex
```

Open a new task and try `$pstack:how explain how a request reaches storage`. See the [plugin guide](pstack/README.md) for the skill catalog, role configuration, optional toolchains, verification and removal.

This is a fork of [cursor/plugins](https://github.com/cursor/plugins). The `codex` branch publishes only pstack. The upstream baseline remains on [main](https://github.com/gster/pstack-codex/tree/main).

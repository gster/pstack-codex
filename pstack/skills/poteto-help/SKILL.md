---
name: poteto-help
description: Guides users through pstack setup, $pstack:poteto-mode, and picking the skill, playbook, or principle for a task. Type $pstack:poteto-help with a question.
---

# Help with pstack

Answer the question and give a prompt the operator can use. Read [the Codex README](../../README.md) for installation and [the runtime guide](../../CODEX.md) for models and workers. For a workflow question, open the corresponding sibling skill or playbook before answering.

Route code navigation to `$pstack:how`, decision history to `$pstack:why`, architecture to `$pstack:architect`, comparing alternatives to `$pstack:arena`, partitioned work to `$pstack:swarm`, and review of a change to `$pstack:interrogate`. Route vague terminology to `$pstack:reframe`, formal models to `$pstack:statechart` and multi-step engineering requests to `$pstack:poteto-mode`. Read the skills directory for other names. Poteto playbooks live under `../poteto-mode/playbooks/`.

If asked how to configure panels, explain `$pstack:setup-pstack` and show how the same role is consumed by the selected workflow. Help returns guidance. Launch the suggested work when the user requests it.

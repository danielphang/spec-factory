# devel-factory-sf

A Claude Code skill that takes a task, a tracked work item or a whole backlog through restated intent, tests
first, a coder and an independent verifier, code review and acceptance, and ends in a pull request with an
evidence report that proves the change works.

Status: version 0.1.0. The skill is a generalisation of a project-specific workflow that has run on one target; this
generic version has not yet been run. The proposal it belongs to is issue #134.

## Install

```
claude plugin marketplace add danielphang/spec-factory
claude plugin install devel-factory-sf@spec-factory
```

Then, in a project: `/devel-factory-sf:devel-factory-sf <task in words | work item id | burn-down> [--gated] [--tier small|standard|high]`.

## Two layers

- **The skill** (`skills/devel-factory-sf/SKILL.md`) holds what is the same in every project: the stages, who may
  check whom, what counts as evidence, how gates are derived, when to stop.
- **`FACTORY_CONFIG.md`**, at the root of each project, holds what that project decides: its commands, where work
  items live, its autonomy policy, protected and guarded paths, environment hazards, budgets and caps. Start from
  `skills/devel-factory-sf/references/config-template.md`. With no config, every cautious default applies: the
  skill opens a pull request and does not merge.

## What is in it

| File | What it is |
|---|---|
| `skills/devel-factory-sf/SKILL.md` | The orchestrator's instructions |
| `references/roles.md` | The brief for each agent role |
| `references/config-template.md` | Every config slot, what it is for, and its default |
| `references/architecture-rubric.md` | The questions the architecture review asks |
| `references/verdict.schema.json` | The shape of each agent's `verdict.json` |
| `scripts/gate.py` | Derives pass, pass-with-fixes or fail from a verdict (needs `python3`) |
| `scripts/report.py` | Builds the tables of an item's evidence report |

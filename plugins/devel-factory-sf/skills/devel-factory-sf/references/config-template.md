# FACTORY_CONFIG.md template

Copy this to `FACTORY_CONFIG.md` at the root of the project and fill in what applies. Keep the section headings:
the skill refers to them by name as **Config: <slot>**. Delete a section to take its default. Write rules, not
history; say why a rule exists when the reason is not obvious, so an agent can apply it to a case you did not list.

The config may add rules and tighten the skill. It may loosen only what these slots offer. It cannot switch off
the skill's principles (evidence behind every claim, nobody checks their own work, never weaken a test).

State each fact once, in the slot it belongs to, and refer to it from elsewhere. A fact written in two slots will
drift.

## Rules for every agent

Project rules that go into every agent's brief, word for word. Keep it short; every agent pays for every line.

*Default: none beyond the skill's own.*

## Commands

- Toolchain and package manager, and anything that must not be used.
- Unit suite: the command, and where it runs.
- Integration run: the command, what it needs (ports, devices, services), and when a change requires it.
- Proof: how to exercise the real thing against a local stand-in.
- Test paths: what the tests-untouched diff covers.
- Authoritative environment: where the rebased suite must be green when local and CI differ.
- Exclusive resources: anything only one lane may use at a time.
- Command form: anything about how commands must be written for the permission rules to match.
- How to run the skill's scripts if `python3` is not on the path.

*Default: discover the commands from the project's own documentation and record what you used in the ledger.*

## Inputs

- Where work items live (tracker, backlog file) and the commands to list, read, comment on and file them.
- How `needs-user` and `blocked` are marked.
- Branch naming, and how a pull request closes its work item.
- How follow-up items are titled.

*Default: tasks come from the user's words; follow-ups go to `FOLLOW-UPS.md` in the evidence root; branches are
`item/<id>-<slug>`.*

## Autonomy policy

- **May do without asking**: e.g. push work branches, open pull requests, merge, file and comment on work items.
- **Never**: actions no run takes under any circumstances; refused and logged, not asked about. Things that must
  not be touched go under Protected resources, not here.
- **Parked for the user**: what is marked `needs-user` and skipped.
- **Policy changes**: whether a reviewer's acceptance is enough to change this file or the permission settings, or
  to weaken a check or gate, or whether the user must approve.

*Default: branch, commit, push the work branch, open a pull request. No merge, no tracker writes (they go to
`FOLLOW-UPS.md`), nothing outside the repository. Policy changes need the user.*

## External budget

Which real external systems an acceptance run may use, how many runs per task, and what must never be done on them.

*Default: none without the user's OK.*

## Caps

Changed numbers for the skill's caps: rounds per loop, attempts per burn-down, design-review rounds. A cap can be
raised or lowered, never removed.

*Default: the skill's numbers.*

## Shipped interface

The documentation a real user gets (README, help text, a skill file). The acceptance agent reads only this, and it
is kept current when behaviour changes. Say when a change needs an acceptance run.

*Default: the README; acceptance when the change alters what a user of the shipped thing experiences.*

## Protected resources

The one list of what belongs to the user and no agent touches (profiles, accounts, directories, running applications), and what
throwaway state tests use instead.

*Default: nothing outside the repository is touched.*

## Guarded surfaces

Allowlists and contracts that only a recorded design decision may widen, where each is enforced, and what must be
recorded when one is widened.

*Default: none.*

## Environment hazards

Conditions that stop some checks from running (a locked screen, no network, a missing device): how to detect each
one, which checks it affects, and how its failures appear in test output so they are read as `not-exercised` and
not as defects.

*Default: none known; record any you meet.*

## Blocking definitions

Project-specific things that are always `blocking`, added to the skill's list. Do not repeat what the skill
already makes blocking (a widened guarded surface, a false success, a failed proof).

*Default: none.*

## Tiers

What makes a change *high* in this project, added to the skill's list.

*Default: none.*

## Evidence

Root folder, per-item folder naming, the ledger's location, and any design or acceptance file names that differ
from `DESIGN.md` and `ACCEPTANCE.md`.

*Default: `evidence/`, `evidence/<item>-<slug>/`, `evidence/INDEX.md`.*

## Learning destinations

Where project facts learned in a run are written (which file, which section), where the installed skill comes
from so that accepted skill changes are sent to its own repository, and which model the independent reviewer
runs on.

*Default: project facts go to this file; skill changes are returned to the user as a diff.*

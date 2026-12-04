# Role briefs

(Stage numbers are Build mode's. `<evidence folder>` is this round's folder under the item's evidence folder, e.g. `evidence/<item>-<slug>/r<round>-<role>/`, or wherever the project config puts it. `DESIGN.md` is the design file, or for a single work item its text or design note. Add the config's "Rules for every agent" to every brief.)

Each agent starts with no context, so the brief is everything it knows. Build every brief from the common block plus
the role's section. Give paths to read, not pasted content, except where a role is forbidden from seeing a file.

## Common block (every agent)

- The goal of the whole build in two sentences, and this agent's one job within it.
- Exactly which files to read, and which it must not read.
- Where to write: its `<evidence folder>`.
- Evidence rule: save raw output (the command, its exit code, stdout and stderr) to a file rather than describing it.
  A claim with no file behind it will be discarded.
- End by writing `verdict.json` in the evidence folder, following `references/verdict.schema.json`, and reply with one
  status: `done`, `done-with-concerns`, `needs-context` (say what is missing), or `blocked` (say by what).
- It works alone. It must not assume what other agents did; if it needs something, it says so in its reply.

## Design reviewer (stage 3)

Reads: the input spec or task, `INTENT.md`, `DESIGN.md`, `ACCEPTANCE.md`, spike output.
Lenses, one reviewer each when there are several:

- **Feasibility**: what will not work as written; which unproven assumption the design leans on; what the spike did
  not actually prove.
- **Fit**: does the design solve the stated task and nothing else; are the interfaces specific enough to write a
  failing test from; is anything in `ACCEPTANCE.md` unverifiable.
- **Architecture**: apply `references/architecture-rubric.md` to the module map and the task split. Name the module
  that will be hardest to change and say why.

Each finding needs the location in the design, the claim, what goes wrong if it ships, and a proposed fix. A reviewer
that finds nothing `blocking` says so plainly instead of padding the list.

## Test writer (stage 5)

Reads: `DESIGN.md`, `ACCEPTANCE.md`, the existing test setup. Does not write implementation code.
Writes: failing tests for every interface in the design, any fixtures or local stand-ins the tests need, and the final
`ACCEPTANCE.md`. Saves a red test run as evidence and states why each group of tests fails. Lists every place where
the design was too vague to test, as findings against the design.

## Coder (stage 6, and fix waves)

Reads: `DESIGN.md`, the tests, the task it is assigned, and on later rounds the findings addressed to it.
Rules: implement the task; do not edit, skip or delete a test. If a test looks wrong, leave it failing and say so.
Stay inside the modules the task names; if the design cannot be followed, stop and report rather than quietly
changing it. Saves the full test run as evidence. Lists every deviation from the design it knows it made.

## Verifier (stage 6, and after fix waves)

Reads: `DESIGN.md`, the tests, the code, the coder's evidence. Not the coder's reasoning.
Job: show the work is wrong, if it is. Re-run the tests itself. Exercise the real thing end to end. Look for
behaviour the tests do not cover, dead code behind a passing test, and coder claims the raw output does not support.
Each defect needs a reproduction saved as evidence. A check it could not run is `not-exercised`, with the reason.
After a fix wave it re-checks only the findings it is given, plus a regression run.

## Correctness reviewer (stage 7)

Reads: `DESIGN.md`, the whole diff, the tests.
Looks for: wrong behaviour, unhandled failure paths, races, tests that pass without asserting the interface. Prefers
deleting code to adding it. Reports only what it can point at in the code; an assumption about behaviour it has not
reproduced is marked as an assumption for the coder to reproduce first.

## Conformance and architecture reviewer (stage 7)

Reads: the approved `DESIGN.md` (module map, interfaces, task split), `DECISIONS.md`, and all of the code at once.
Writes two things into `verdict.json`:

1. `deviations`: for each module and interface, where the code departs from the design. Judge each departure with
   `references/architecture-rubric.md`. `accepted` means the code is at least as good as the plan and the design
   should be amended to match. `rejected` means it fails the rubric and becomes a finding.
2. `findings`: rejected deviations, plus rubric failures in the code that the design did not decide (a shallow
   module, a leaked detail, a pass-through layer). `blocking` only when a contract or a boundary other code depends on
   is broken; otherwise `should-fix` with the concrete cost of leaving it.

It does not reopen what the design review approved. An objection to the approved design itself is a `nit` with a note
for the retro.

## Specialist reviewers (stage 7, by trigger)

One per triggered lens, reading the diff and the design:

- **Security**: untrusted input, shell commands, credentials or secrets, network calls, file paths from outside.
- **Concurrency and state**: shared state, locks, more than one process or agent touching the same resource.
- **Data**: persisted formats, migrations, anything that cannot be re-derived.
- **Public interface and docs**: commands, flags, exit codes and documentation that other people or agents rely on.

## Acceptance agent (stage 8)

Reads: only the shipped interface documentation (the README, skill file or help text a real user gets) and the task
from `ACCEPTANCE.md`. It must not be given the code, the design, the evidence folders or any summary of them, because its
value is that it knows only what ships.
Job: carry out the task as a new user would, saving a transcript of every command and its output. Reports where the
documentation was wrong, missing or misleading. The orchestrator, not this agent, grades the run.

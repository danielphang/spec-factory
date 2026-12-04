# Architecture rubric

Used twice: on the module map and task split before any code exists (stage 3), and on the finished code as a whole
(stage 7). The questions are the same; before coding they are answered from the design, afterwards from the code.

The aim is software that is simple to read and cheap to change. Answer each question with a location and a
consequence. "This module is shallow" is not a finding; "callers of the storage module must know the retry order,
the timeout and the connection id to save anything, so a change to any of them touches four files" is.

## Module depth and information hiding (after Ousterhout, *A Philosophy of Software Design*)

1. **Is each module deep?** Its interface should be much smaller than what it does. Flag a module whose interface is
   about as complicated as its implementation, and any layer that only passes calls through.
2. **What does each module hide?** Name the one design decision each module keeps to itself. Flag a decision that
   leaks: the same knowledge (a format, an ordering, a timeout) needed in more than one module.
3. **Is complexity pulled downward?** A module should absorb difficulty so its callers do not have to. Flag
   configuration and special cases pushed up to every caller.
4. **Does each layer have its own abstraction?** Flag adjacent layers that expose the same concepts, and interfaces
   shaped by how the code happens to be written rather than by what callers need.
5. **Are errors designed out where possible?** Prefer an interface that cannot be misused to one that reports misuse.
   Flag exceptions that every caller must handle the same way.
6. **Is it somewhat general-purpose?** An interface slightly more general than today's one caller is usually simpler.
   Flag an interface that names its only caller's situation.
7. **Can a reader tell what is not obvious?** Names say what a thing is; comments say what the code cannot: why, units,
   invariants. Flag code that is only clear to someone who read the design.

## Domain modelling (after Evans, *Domain-Driven Design*). Apply only when there is a real domain model

8. **One language.** The same thing has the same name in the spec, the design, the code and the tests. Flag synonyms
   and names borrowed from the implementation.
9. **Boundaries.** Where two parts of the system mean different things by the same word, there is an explicit
   boundary and a translation at it. Flag a model shared across that boundary.
10. **Invariants have an owner.** Each rule that must always hold is enforced in one place that all changes go
    through. Flag invariants checked by callers.
11. **Domain logic is separate from plumbing.** Flag business rules written inside transport, storage or UI code.

## Whole-picture checks

12. **Change test.** Pick the two most likely future changes. How many modules does each touch? More than one or two
    means a boundary is in the wrong place.
13. **Could something be deleted?** Name any module, option or abstraction with a single use and no stated reason.
14. **Task split (stage 3 only).** Does each task map to whole modules with a stated interface, so that tasks can be
    built and tested without knowing each other's internals?

A small tool rarely needs questions 8 to 11. Skip what does not apply instead of forcing an answer.

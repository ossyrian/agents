---
name: principle-redesign-from-first-principles
description: Apply when you integrate a new requirement into an existing design, when you add code that has siblings, or when a change needs a workaround or a third guard, flag or special case of one kind. Take the model from the from-scratch design and the conventions from the siblings.
---

# Redesign from first principles

When you integrate a change, do not bolt it onto the existing design. Redesign as if the
requirement had been a foundational assumption from the start.

- Read all the affected files, and understand the current design. Find how the siblings
  do the same job, and what the user set earlier in the session or in earlier commits.
  For what the owners chose and where the code is going, use
  `principle-read-history-and-tickets-first`.
- Ask: "If we wrote this from scratch with this new requirement, what would we build?"
- Carry the change through every reference: types, tests, docs, examples and rationale
  sections.
- Think about the whole redesign, then deliver it in steps.

This is how you keep options open when you change an existing design. A workaround, or
the third guard, flag or exception of one kind, shows that an earlier change skipped it.

## Model from scratch, conventions from the siblings

The from-scratch question decides the model: the types, the states and who owns what.
The siblings decide the conventions: file layout, how options are passed, names, and
which helpers exist. A from-scratch design in this repo uses those conventions too,
unless they are the flaw.

An agent sees only part of the system, and it copies what it sees. A change that is
correct in one file can still break a convention that the agent never read, and a change
that copies a flawed convention spreads it.

## Pick the kind of change

| The from-scratch design...                                   | Change                                                 |
| ------------------------------------------------------------ | ------------------------------------------------------ |
| is the current one plus a new piece                          | **Add** it in the shape of its siblings                |
| has the current structure, made broader                      | **Extend** that structure. Do not build a parallel one |
| has a different model                                        | **Rework** the model, then express the cases in it     |
| shares a flaw with the siblings                              | **Rework** the flaw in its own commit, and say so      |
| has no place for code that is unused, duplicated, or retired | **Remove** it, first                                   |

When you add or extend, **reuse the existing helper, constant or enum.** Before you
write one, search for the value and the concept. If one exists, import it. If one is
close, extend it or derive from it. A second copy is a second source of truth, and it is
wrong as soon as the first one changes.

Do not copy a flaw silently, and do not diverge from the siblings silently.

## Say when you take the faster path

Sometimes the faster change is the right one: an incident, a deadline, a throwaway
script, or a rework that costs more than it saves. Say in one line of your report what
you chose and what it costs later. For example: "This adds a fourth guard instead of
fixing the timeout model. It is faster now. The model still needs the rework."

## Example cases

- **The seventh guard.** A browser tool had six timeout guards. A seventh was proposed,
  and it read liveness from log lines. The fix was to write the timeout model once and
  move the six guards into it.
- **Breaking the pattern.** A refactor added registry, options, constants and
  customizations files. The user said that none of them had a good reason. They broke
  the pattern of the sibling modules, in which a `ThingOptions` object goes into
  `Thing(options)`.

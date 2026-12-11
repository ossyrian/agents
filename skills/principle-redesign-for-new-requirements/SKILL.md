---
name: principle-redesign-for-new-requirements
description: Apply when you add a requirement to an existing design, or when a change needs a workaround or a third guard, flag or special case of one kind. Decide what you would build from scratch, pick the change that gets there (add, extend, rework, remove, fix elsewhere or config), and name any faster path you take instead.
---

# Redesign for new requirements

Agents write most of what we ship. A person who did not write it maintains it. When you
add a requirement, do not add it as a special case on top of the design. Redesign as if
the requirement had been a foundational assumption from the start. The result may delete
more than it adds.

This skill applies to code, tests, docs, skills and prompts.

1. Read all the files that the change affects, and understand the current design.
2. Ask: "If we wrote this from scratch with this new requirement, what would we build?"
3. Pick the kind of change that turns the current design into that design. Use the table
   below.
4. Carry the change through every reference: types, tests, docs, examples and rationale
   sections.
5. Plan the whole redesign first. Then deliver it in steps. Remove first, as in
   `principle-subtract-before-you-add`. Put the model change in its own commit, before
   the commits that use it.
6. Present the redesign and name the flaw that it fixes. See
   `principle-do-the-work-instead-of-asking`.

## Pick the kind of change

| Situation                                                       | Change                                                                      |
| --------------------------------------------------------------- | --------------------------------------------------------------------------- |
| The from-scratch design is the current one plus a new piece     | **Add** it in the shape of its siblings                                     |
| The from-scratch design has the current structure, made broader | **Extend** that structure. Do not build a parallel one                      |
| The from-scratch design has a different model                   | **Rework** the model, then express the cases in it                          |
| The code is unused, duplicated, or supports something retired   | **Remove** it                                                               |
| The cause is in config, data or a caller                        | **Fix it there,** as in `principle-fix-the-cause-not-the-symptom`           |
| Behavior must differ by environment or deploy                   | Make it **config**, read at the edge. Do not branch on the environment name |

A workaround, or the third guard, flag or exception of one kind, shows that an earlier
change skipped this redesign. The model is the problem, not the missing patch.

## Say when you take the faster path

Sometimes the faster change is the right one: an incident, a deadline, a throwaway
script, or a rework that costs more than it saves. Say in one line of your report what
you chose and what it costs later. For example: "This adds a fourth guard instead of
fixing the timeout model. It is faster now. The model still needs the rework."

## Self-check

- [ ] I know what I would build from scratch with this requirement, and I chose to add,
      extend, rework, remove or fix elsewhere on purpose.
- [ ] Every new file, type, layer or section has a one-sentence reason.
- [ ] The change reaches every type, test, doc and example that refers to it.
- [ ] If I took a faster path, my report names it and its cost.

## Example case

- **The seventh guard.** A browser tool had six timeout guards. A seventh was proposed,
  and it read liveness from log lines. The fix was to write the timeout model once and
  move the six guards into it.

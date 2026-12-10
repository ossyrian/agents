---
name: principle-pick-the-kind-of-change
description: Use before you write, review or ship a change to code, tests, docs, skills or prompts, and before you add a guard, special case, file, layer, section or test. Pick the kind of change (add, extend, rework, remove, fix elsewhere or config), with the from-scratch design in mind.
user-invocable: false
---

# Pick the kind of change

Agents write most of what we ship. A person who did not write it maintains it. Pick the
change that leaves that person the simplest design. It may delete more than it adds.

Remove before you add. See `principle-subtract-before-you-add`.

This skill applies to code, tests, docs, skills and prompts. For rules that are specific
to one language, follow the house style skill for that language.

## Pick the kind of change

First decide what you would build if the requirement had been there from the start. See
`principle-redesign-for-new-requirements`. Then pick the change that turns the current
design into that design.

| Situation                                                       | Change                                                                      |
| --------------------------------------------------------------- | --------------------------------------------------------------------------- |
| The from-scratch design is the current one plus a new piece     | **Add** it in the shape of its siblings                                     |
| The from-scratch design has the current structure, made broader | **Extend** that structure. Do not build a parallel one                      |
| The from-scratch design has a different model                   | **Rework** the model, then express the cases in it                          |
| The code is unused, duplicated, or supports something retired   | **Remove** it                                                               |
| The cause is in config, data or a caller                        | **Fix it there.** It may need no code change                                |
| Behavior must differ by environment or deploy                   | Make it **config**, read at the edge. Do not branch on the environment name |

## Self-check

- [ ] I can name the pattern, and I chose to add, extend, rework, remove or fix
      elsewhere on purpose.
- [ ] Every new file, type, layer or section has a one-sentence reason.

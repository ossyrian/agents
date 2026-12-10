---
name: principle-redesign-for-new-requirements
description: Use when you add a new requirement to an existing design, or when a change needs a workaround or is the Nth patch of one kind. Do not add the requirement as a special case. Redesign as if the requirement had been there from the start, then deliver the redesign in steps.
user-invocable: false
---

# Redesign for new requirements

When you add a requirement to an existing design, do not add it as a special case on top
of the design. Redesign as if the requirement had been a foundational assumption from
the start.

1. Read all the files that the change affects, and understand the current design.
2. Ask: "If we wrote this from scratch with this new requirement, what would we build?"
3. If the from-scratch design differs from the current one, change the model. Then
   express the existing cases in it.
4. Carry the change through every reference: types, tests, docs, examples and rationale
   sections.
5. Plan the whole redesign first. Then deliver it in steps. Put the model change in its
   own commit, before the commits that use it.
6. Present the redesign and name the flaw that it fixes. See
   `principle-do-the-work-instead-of-asking`.

A workaround, or the third guard, flag or exception of one kind, shows that an earlier
change skipped this redesign.

## Self-check

- [ ] I know what I would build from scratch with this requirement, and my change turns
      the current design into it.
- [ ] The change reaches every type, test, doc and example that refers to it.

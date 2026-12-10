---
name: principle-follow-existing-patterns
description: Use before you write a change that has siblings, before you write a helper, constant or enum, and when a change needs a workaround or is the Nth patch of one kind. Find how siblings do the job and follow it, reuse existing helpers, and say so when the pattern itself is flawed.
user-invocable: false
---

# Follow existing patterns

An agent sees only part of the system. It can add code that is correct in one file and
still break a pattern that it never saw. Agents also copy what they see. Several bad
examples in these principle skills were copied into three or four files after the first
one set the pattern.

## Find the pattern

Answer these questions before you write. Put the answers in your plan when the change is
not trivial.

1. **What is the pattern?** How do siblings do the same job? What did the user set
   earlier in the session or in earlier commits? For names and files, see
   `principle-name-things-by-what-they-do`.
2. **Does my change follow the pattern, extend it, or work around it?** A workaround
   shows that the design does not fit the requirement. Redesign instead. See
   `principle-redesign-for-new-requirements`.
3. **Is the pattern itself the problem?** A change that follows a bad pattern spreads
   it. If siblings share a flaw, fix the flaw in its own commit and say so in your
   report. Do not copy the flaw silently, and do not diverge silently.
4. **Is this the Nth patch of one kind?** At the third guard, flag or exception, stop.
   The model is the problem, not the missing patch.

To learn what the owners chose and where the code is going, use
`principle-read-history-and-tickets-first`.

**Reuse the existing helper, constant or enum.** Before you write one, search for the
value and the concept. If one exists, import it. If one is close, extend it or derive
from it. A second copy is a second source of truth. It is wrong as soon as the first one
changes.

## Self-check

- [ ] If the pattern is flawed, I said so. I did not copy it silently.
- [ ] I am not adding the Nth guard, flag or special case of one kind.
- [ ] I reused existing helpers, constants and enums instead of copying them.

## Example cases

- **The seventh guard.** A browser tool had six timeout guards. A seventh was proposed,
  and it read liveness from log lines. The fix was to write the timeout model once and
  move the six guards into it.
- **Breaking the pattern.** A refactor added registry, options, constants and
  customizations files. The user said that none of them had a good reason. They broke
  the pattern of the sibling modules, in which a `ThingOptions` object goes into
  `Thing(options)`.

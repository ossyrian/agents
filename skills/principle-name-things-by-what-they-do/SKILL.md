---
name: principle-name-things-by-what-they-do
description: Use when you name a function, class, variable, module or file. Name the domain action or thing, not the mechanism, and match sibling file names.
user-invocable: false
---

# Name things by what they do

**Name the action, not the mechanism.** Write `assignQueueItem`, not `handle`.

**Name what a class is.** A Manager, Wrapper, Factory or Handler name rarely says it. If
the docstring of the class already says "store", "facade" or "envelope", use that word.

| Bad                                                        | Good                     |
| ---------------------------------------------------------- | ------------------------ |
| `ChatConversationManager` (only database reads and writes) | `ConversationStore`      |
| `AccountWrapper` (has `unwrap()`)                          | `AccountEnvelope`        |
| `TokenManager` (acquires, refreshes)                       | `TokenProvider`          |
| `WorkItemHandler` (fetches from a helpdesk API)            | `HelpdeskWorkItemSource` |

**Give a variable one meaning.** A short name is fine when its scope says what it holds:
`o` in `for o in orders`. Name it fully when a reader could mistake it, and never let
one name hold two things.

## Files

Match the sibling pattern. A new file in a directory of `kebab-case.ts` services is a
`kebab-case.ts` service. If the pattern is unclear, follow the closest sibling and name
the choice in your report.

## Self-check

- [ ] Names are domain words, not mechanics or jargon. New file names match their
      siblings.

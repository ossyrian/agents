---
name: principle-name-things-by-what-they-do
description: Apply when you name a function, class, variable, module or file. Use the domain word for what it does or is, not the mechanism, and match sibling file names.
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

**Match the length of a variable name to its scope.** A short name is fine when its
scope says what it holds: `o` in `for o in orders`. Name it fully when a reader could
mistake it. For one name with two values, see `principle-make-code-easy-to-follow`.

## Files

Match the sibling pattern. A new file in a directory of `kebab-case.ts` services is a
`kebab-case.ts` service. If the pattern is unclear, follow the closest sibling and name
the choice in your report.

## Self-check

- [ ] Names are domain words, not mechanics or jargon. New file names match their
      siblings.

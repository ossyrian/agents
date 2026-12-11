---
name: principle-model-the-domain
description: Apply when you write stateful logic, or when code branches a lot or repeats an assumption about a shape across files.
---

# Model the domain

Encode the domain in a data structure instead of scattering it across conditionals. The
right structure makes invalid states unrepresentable and deletes branches.

Reach for:

- a state machine instead of scattered booleans or phase checks
- a typed model instead of loose parameters
- a map, registry or discriminated union instead of branches spread across files
- a reducer instead of ad hoc mutations
- an index, queue or normalized collection where the access pattern calls for it

When the rules are uniform, make them data. A table or a map of rules is easier to
extend and test than a chain of `if` branches. Use branches, or `match` and `switch`,
when the cases differ in kind. Model with the language's own types, such as a struct,
record, enum, dataclass or class, whichever the codebase already uses.

Do not force it. Keep boring code when the shape is clear, local and unlikely to grow. A
plain loop is often clearer than a clever `reduce`. Distrust an abstraction that adds
indirection without removing branches or invalid states.

The sign that you skipped this: a feature that grows an `if`/`else` chain by one more
branch, or a second boolean that must stay in sync with the first.

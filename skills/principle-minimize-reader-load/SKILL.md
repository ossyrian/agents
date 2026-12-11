---
name: principle-minimize-reader-load
description: "Apply when you review or shape code that is hard to trace. Count the layers between a question and its answer, and the hidden state that a reader must hold. Collapse wrappers with one caller, and shrink mutable scope."
---

# Minimize reader load

Reader load is the work a reader must do to understand code. It has two independent
axes: the layers to trace between the question and the answer, and the hidden or mutable
state to hold in their head. Guard both.

- **Collapse layers that only forward:** wrappers with one caller, adapters with no
  second implementation, and methods that only pass their arguments on. Inline them.
- **Extract a helper only when it is reused,** or when naming a chunk makes a long,
  multi-step caller readable. Long and flat is fine. Short and dense, with nested
  branches and mixed concerns, is the problem.
- **Shrink the scope of state:** returns over mutations, locals over fields, fields over
  module state, module state over globals. Derive a value instead of keeping two copies
  in sync.
- **Give each value one name.** Do not reuse a variable for a second meaning.
- **Name an invariant once, at the boundary,** not in every consumer.

The test: can a new reader answer "where does X come from?" and "what can change X?" in
under 30 seconds? If not, cut layers or cut state.

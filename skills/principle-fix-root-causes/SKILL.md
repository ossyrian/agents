---
name: principle-fix-root-causes
description: Apply when debugging. Trace each symptom back to the first place the system went wrong and fix it there. A guard is a fix only when the state it handles is legitimate.
---

# Fix root causes

Fix the fault, not the place where it showed. The root cause is the first place the
system did something it must not do, or failed to handle a state it must handle. It is
often in config, data or a caller, and the fix there may need no code change.

- **Reproduce first.** Ask "why" until the answer is a wrong decision in the code,
  config or data. When you are stuck, instrument the code and read the actual state.
- **Ask whether the state that caused the symptom is legitimate.** If it is, handle it
  where the code broke. If it must never exist, a check at the symptom hides the bug.
  Find what produced the state. Guards, retries, swallowed errors, clamped values and
  discarded state are the usual ways to hide a bug.
- **Fix the pattern, not the instance.** Find every place with the same fault.
- **If the deciding fact took a deep search,** propose a cheap signal that is always on
  and would have shown it at first look, such as a log field, a metric or a check.

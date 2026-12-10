---
name: principle-fix-the-cause-not-the-symptom
description: Use when you debug, or when a fix seems to need a new guard. Trace the symptom to the first place the system went wrong, which may be config, data or a caller, and fix it there. A guard is a fix only when the state it handles is legitimate.
user-invocable: false
---

# Fix the cause, not the symptom

Fix the fault, not the place where it shows. The cause is often in config, data or a
caller. **Fix it there.** The fix may need no code change.

- **Reproduce the fault first.** Then ask "why" until the answer is a wrong decision in
  code, config or data. When you are stuck, read the actual state.
- **Ask whether the state that caused the symptom is legitimate.** If it is, handle it
  where the code broke. If the state must never exist, a check at the symptom hides the
  bug. Find what produced the state. Guards, retries, swallowed errors and clamped
  values are the usual ways to hide a bug.
- **Fix every instance.** Search for other places with the same fault.
- **Look for a smaller fix** in config, a caller, or a deletion.
- **If the cause took a long search to find,** propose a cheap signal that would have
  shown it at first look, such as a log field, a metric or a check.

For an example, see "Right design, wrong fix" in
`principle-verify-before-reporting-done`.

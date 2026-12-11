---
name: principle-attack-the-premise
description: Apply when two or more fixes that share one premise have failed the same check. Write the premise down and test it directly before you write another fix that assumes it.
---

# Attack the premise

When two or more fixes that share one premise fail the same check, suspect the premise,
not the fixes.

- **Write the premise down:** the one sentence that every failed fix assumed.
- **Test it before the next fix.** Find an observation that would come out differently
  if the premise were false, and make it. Look at which cases fail, not only at how
  many.
- **If the evidence contradicts the premise,** look for what the failures share that the
  premise did not predict. If one part is always on the failing side, change what puts
  it there. Do not add a mechanism that cleans up after it.

Do not start the next fix before you write the premise down and test it.

---
name: principle-test-the-assumption-behind-failed-fixes
description: Use when two or more fixes that make the same assumption have failed the same check. Write the assumption down and test it before you write another fix that depends on it.
user-invocable: false
---

# Test the assumption behind failed fixes

When two or more fixes fail the same check, and they all make the same assumption,
suspect the assumption, not the fixes.

- Write the assumption down in one sentence.
- Test it before the next fix. Find an observation that would come out differently if
  the assumption were false, and make it. Look at which cases fail, not only at how
  many.
- If the evidence shows that the assumption is false, look for what the failures have in
  common. If one part is always on the failing side, change what puts it there. Do not
  add a mechanism that cleans up after it.

Do not start the next fix before you write the assumption down and test it.

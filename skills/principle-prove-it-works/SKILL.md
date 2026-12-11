---
name: principle-prove-it-works
description: "Apply after you complete a task, before you report it done, and before you pass on the verdict of a subagent. Verify against the real artifact (run the feature, read the actual value, read the diff), not a proxy, a self-report or \"it compiles\"."
---

# Prove it works

Verify every output against the real thing: run the feature, read the actual value, and
read the diff. Proxies do not count: file times, self-reports, cached output and "it
compiles".

- **Run the checks after your last edit.** A result from an earlier run describes code
  that no longer exists.
- **When a check fails, suspect the observation before the system.** Confirm that the
  check looked at the right thing.
- **Script the check when you can.** A script that runs the comparison again gives the
  same answer each time. Keep its output where the human can see it. Commit it only when
  the trail must be auditable later.
- **Do not present a guess as a finding.** Finish the check, or label the point
  unverified.
- **The verdict of a subagent is a self-report.** Read the change yourself before you
  pass the verdict on. A reviewer that checks only correctness approves a well-written
  wrong approach.

For tests, use `test-driven-development`.

## Example case

- **Stale test count.** A PR reported "97 passed" from a run before the last edit, and
  CI failed. The end-to-end test, run after the last edit, found a real bug that the
  unit tests missed.

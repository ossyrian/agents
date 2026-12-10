---
name: principle-verify-before-reporting-done
description: Use before you report done, a result or a finding, when you review a change, and before you pass on the verdict of a subagent. Check the real thing after your last edit, check that the approach is right and not only correct, and label what you did not check.
user-invocable: false
---

# Verify before you report done

- **Do not present a guess as a finding.** Finish the check, or label the point
  unverified.
- **Check the real thing.** Run the feature, read the actual value, and read the diff. A
  self-report, cached output or "it compiles" is not proof.
- **Run the checks after your last edit.** A result from an earlier run describes code
  that no longer exists.
- **When a check fails, suspect the observation before the system.** Confirm that the
  check looked at the right thing.
- **Script a check that you will run more than once.** A script gives the same answer
  each time, and the user can run it again.

Tests are the main proof that code does what was meant. For when and how to write them,
use `test-driven-development`.

## Review the approach

A correct diff can take the wrong approach. Review with the questions in
`principle-follow-existing-patterns` and `principle-pick-the-kind-of-change`. Ask
whether a smaller fix exists in config, a caller, or a deletion.

The verdict of a subagent is a self-report. If a subagent reviewed the change, read the
design yourself before you pass on its verdict. A reviewer that checks only correctness
approves a well-written wrong approach.

## Self-check

- [ ] I followed `test-driven-development` for any test I ran, added or changed.

## Example cases

- **Stale test count.** A PR reported "97 passed" from a run before the last edit, and
  CI failed. The end-to-end test, run after the last edit, found a real bug that the
  unit tests missed.
- **Right design, wrong fix.** A service had an opt-out flag for a companion tool. A new
  planner rule injected the tool anyway, and a reviewer approved it because the code was
  correct. The design was wrong, because the rule bypassed the opt-out. The fix was one
  config line, or a `depends_on` field. It needed no new rule.

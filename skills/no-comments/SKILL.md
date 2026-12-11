---
name: no-comments
description: Spawn Comment Sicko, a subagent that deletes comments and flags the code they excuse, then fix the accepted findings and offer checks for claimed constraints.
disable-model-invocation: true
---

# No comments

Comment Sicko is a subagent that deletes comments and names the code they excuse. Defer
to its fresh view. You judge its work and fix the code.

## Scope

Use the files or diff that the user names. Otherwise use the diff of the working tree,
untracked files included, against the base branch, default `main`.

## Steps

1. Run `scripts/snapshot` from this skill's directory in the repo, and keep the tree id
   as `before`. Call `agent_spawn` with `label: comment-sicko`, `systemPrompt` set to the
   absolute path of `references/comment-sicko.md` in this skill's directory, and the
   scope as its task: the repo path, the base branch and the file list. Do not restate
   its rules. End your turn. Its report wakes you.
2. Run `scripts/snapshot` again as `after`, and read `git diff <before> <after>`. Reject
   edits to application code, edits outside the scope, deletions of comments that an
   exception protects, `MUST KILL` flags with false reasons, and flags on code that is
   kept on purpose. A reshape flag on a surprise in our own code stays actionable. Do
   not restore that comment. A keep survives only with proof that it is about something
   we cannot change. Find scoped lint and type suppressions that it missed. A
   suppression of a correctness or safety rule is an actionable `MUST KILL`. Restore a
   deletion only with the exact exception and proof in scope, with
   `git restore --source=<before> --worktree -- <file>` or a hand edit. Before you accept
   a thin kill or keep of an `IMPORTANT` or `do not remove` comment, trace its symbol or
   follow the **why** skill on it. If a kill is ambiguous, do not restore. If a keep is
   refuted or still ambiguous, delete it. For a rejected report, undo its edits from
   `before` and spawn it once more with the failure named. If the second report fails
   too, report it open and stop: `/no-comments` failed.
3. Fix trivial accepted flags directly: delete a dead path, drop a parameter, or use the
   real API. If any fix needs a new shape, sketch one shape for the whole accepted set
   and the code around it, with the **principle-redesign-from-first-principles** skill.
   Stop at the sketch. Step 4 builds it.
4. Make the smallest root-cause fix in scope. Remove each workaround the flags name. If
   the root cause is outside the scope, make the smallest fix in scope and report the
   rest open. The **principle-fix-root-causes** and
   **principle-redesign-from-first-principles** skills guide intent only. Neither lets
   you widen the scope or fix instances outside it. Never add a guard for a symptom.
5. Constraint comments say `do not remove`, `do not change wording`, or `talk to X before
   changing`. Leave keeps about things we cannot change. For the rest, offer the
   cheapest check in scope: a type, a runtime assertion, a test or a lint rule. Wait for
   the user to approve it. In an unattended run, encode only what the user approved
   beforehand. If approved, add the check, prove it fails on a violation, then delete the
   comment. Otherwise delete the comment, report the constraint open, and sketch the
   work outside the scope.
6. Report the deletion count, restored comments, reruns, the sketch, fixes, offered
   checks, added checks, constraints with no check, and other open work.

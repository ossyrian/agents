---
name: correct
description: Find the mistakes that agents keep making in a repo, and make each one impossible. Try architecture first, then types, then a lint whose error names the fix, then a test, and write prose last. Prove that each check fails on a real past mistake. Run it again each time the user corrects you for a repeat.
disable-model-invocation: true
---

# Correct

The user keeps correcting agents in this repo for the same mistakes. Change the repo so
that the next agent cannot make them.

Assume that every contributor is an agent that sees only the files it opened, copies the
nearest example, and takes the shortest path that compiles. Design the repo so that a
change that looks right from one file is right for the whole repo.

## 1. Find the classes of mistake

Read the recent commits, reverts, PR review comments, the repo's `AGENTS.md` or
`CLAUDE.md`, and comments that explain workarounds. Include the corrections from this
session. Group the mistakes into classes. A class counts once it has happened twice.

## 2. Fix each class at the highest level that works

1. **Remove it with architecture.** Give each piece of state one owner, and each task
   one supported way. Hide internals, so that the wrong import fails. Replace lists that
   must be kept in sync by hand with one source of truth. Delete old ways and dead code
   that an agent would copy.
2. **Enforce it with types,** so that the bad state cannot be written.
3. **Enforce it with a lint** when bad code still compiles: the repo's linter, or an
   ast-grep rule in the repo's `sgconfig.yml` for a pattern the linter cannot express.
   The error names the file, type or function to use instead. If the pattern is already
   common, fail only when a change adds more.
4. **Test the behavior.** Fix or delete each test that still passes when the behavior
   breaks, or that fails when only the internals change.
5. **Write prose last, only for judgment calls.** Nothing fails when an agent skips it.

For how to pick the check, write its error and prove it, read
`../no-prose/references/encoding-rules-as-checks.md`, relative to this file.

## 3. Put the check in the repo, as an error

The check belongs to the repo, in the config that its pre-commit hook and CI already
run. Run the same command locally and in CI. A check that only warns is prose with extra
steps.

The personal rules in `~/dev/ossyrian/agents/rules` (`/opt/tau/rules` in tau) are
suggestions that apply in every repo and never block. Do not put a repo's fix there. If
a class of mistake shows up in more than one repo, propose a personal rule as well, and
say so in your reply.

## 4. Fix and prove

Fix the most frequent classes now, with one commit for each class. Prove that each new
check fails on a real past mistake: check out or recreate the bad code, run the check,
and see it fail with your message. An exception goes on the offending line, with a
reason, an expiry date, and the approval of a person.

## 5. Keep only judgment rules as prose

The checks are the record of what is enforced. Do not list them again in prose. Keep a
short section in the repo's `AGENTS.md` for the rules that no check can enforce, with
one sentence and one short example each.

When the user corrects you, fix the mistake. Then check whether a rule for it already
exists. If it exists only as prose, the mistake is a repeat: fix it at the highest level
in the same change, and delete the prose. Delete a rule when its mistake can no longer
happen.

## Reply

List each class with its evidence, the level that you picked, and why a higher level did
not work. Name any class that also needs a personal rule.

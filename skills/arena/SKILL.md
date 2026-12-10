---
name: arena
description: Build three competing prototypes of one request in parallel, prove each against the user's success criteria, let the user pick one and borrow from the others, and record the run in Lavish pages. It works only in tau, because it needs the subagent and Lavish tools. Run with /skill:arena <request>.
disable-model-invocation: true
---

# Arena

Three subagents each build a version of the prototype the user requests. You never build
a version. You work out the success criteria with the user, collect evidence against
them, and finish the version the user picks.

`scripts/arena` in this skill's directory runs the fixed steps. Run it with no arguments
for usage. Open a `write_todos` plan with one entry per step before you start.

## 1. Agree on the criteria

1. Pipe the user's request, word for word, to `scripts/arena setup <task> [repo]`. Pass
   the repo under `/workspace` that the request names, or leave it out for a scratch
   repo. The saved request is all the builders get, so never rewrite it or add criteria
   or hints to it.
2. Turn each success criterion the user gave into a check you can run and show evidence
   for, without changing what it means. If the request gives no criteria, ask for them.
   Never make them up.
3. Write `.arena/<task>/criteria.html` with the request, each criterion and its check,
   and the three builder models. Open it with `lavish_open`. Revise it until the user
   approves. Save the result to `.arena/<task>/criteria.md`, with each criterion as a
   heading `## R1 <name>`, `## R2 <name>` and so on. An ERD reuses these ids.

## 2. Build in parallel

For each builder n from 1 to 3, call `subagent_create` with `label: arena-<task>-<n>`,
`cwd` set to `.arena/<task>/build-<n>`, and a model from this list:
`claude-fable-5:high`, `gpt-5.6-sol:high`, `gemini-3.1-pro:high`. If a model is
rejected, take one from the list the error gives and record the swap. Send each builder
the output of `scripts/arena message` with `subagent_send` and `wait: false`.

Wait for each builder with `subagent_wait` and `timeoutMs: 1800000`. If a builder fails,
carry on with the rest, provided at least two remain, and record the dropout. Call
`subagent_destroy` on each builder when it is done.

## 3. Collect the evidence

Check each version yourself. Builders never supply evidence. Run `scripts/arena checks`
and do all your work in the check worktrees it prints. Commit your check code there. For
each criterion, run its check and write `.arena/<task>/evidence/<n>/<id>.md`. Its first
line is pass, partial or fail. Then come `command:`, `commit:` with the check branch
SHA, and `date:`, so an ERD can rerun and date the claim. The rest is the evidence: test
output, run output, or a link to a Playwright screenshot saved next to it. Do not put
secrets or customer data in evidence. A fail is a result, so write it plainly.
`scripts/arena verify` must pass before you go on.

## 4. The user picks

Write `.arena/<task>/pick.html` and open it with `lavish_open`. For each version show:

- the verdict and evidence for each criterion
- a module diagram from its `DESIGN.md`
- its API and data shapes, side by side with the other versions
- what it faked

The user names the winner and what to borrow from the others.

## 5. Finish the winner

Run `scripts/arena finish`. Rewrite each borrowed idea by hand so it fits the winner's
design. Don't paste code across. Update `DESIGN.md`, and commit. Run every check again
into `.arena/<task>/evidence/final/`, and run `scripts/arena verify` with `final`.

## 6. Record the run

Write `.arena/<task>/result.html` and open it with `lavish_open`. It holds the request,
the criteria, each version's evidence and design, the pick, each borrowed idea and its
source, what was dropped and why, any dropouts or swapped models, the final design, the
final evidence, and the branch name. End the review with `lavish_stop`.

When the user is done, run `scripts/arena cleanup`. It removes the worktrees and keeps
every branch, because an ERD cites the losing versions and the check code. Never push.

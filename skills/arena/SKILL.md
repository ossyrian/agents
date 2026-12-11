---
name: arena
description: Run three builder subagents on one prototype request, judge their versions against criteria agreed with the user, let the user pick one, and finish it. Use when the user says "arena", or asks for competing prototypes, several versions to compare, or a build-off between models.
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
   repo. Check that the build worktrees contain the code the request points to.
2. The saved request is all the builders get. Never rewrite it or add your own criteria
   or hints. Pipe each clarification from the user, word for word, to `scripts/arena
   clarify`. Put facts about the machine, such as no Docker, a local service or an
   endpoint, in a separate list and mark it as yours.
3. Turn each success criterion the user gave into a check you can run and show evidence
   for, without changing what it means. If the request gives no criteria, ask for them.
   Never make them up. Before you derive criteria from a skill, read that skill in full,
   and cite only skills you read.
4. Passing tests does not show that a prototype works. Include a criterion that starts the
   version's own stack as separate processes on local backends, from its `DESIGN.md`,
   and sends it real work. Include one that runs a real task the user names through the
   version and through the current system, and compares the results. Ask the user for
   that task.
5. Write each check as a command or test and its pass condition. Drop checks that no
   tool can run, and say so.
6. Write `.arena/<task>/criteria.html` with the criteria and their checks, the builder
   models, and the exact message each builder gets, which `scripts/arena message`
   prints. Open it with `lavish_open`. Revise it until the user approves. Save the
   result to `.arena/<task>/criteria.md`, with each criterion as a heading `## R1
   <name>`, `## R2 <name>` and so on. An ERD reuses these ids.

## 2. Build in parallel

For each builder n from 1 to 3, call `subagent_create` with `label: arena-<task>-<n>`,
`cwd` set to `.arena/<task>/build-<n>`, and its model. If a model is rejected, take one
from the list the error gives and record the swap. Send each builder the output of
`scripts/arena message` with `subagent_send` and `wait: false`. Add a
`subagent_alert_add` rule that fires when a builder reads `.arena/<task>/` outside its
own worktree. A builder that saw the criteria or another version is contaminated.
Record the contamination and show it to the user at the pick.

Wait for each builder with `subagent_wait` and `timeoutMs: 1800000`. After each wait,
check each builder's commits, uncommitted files and pane. When a builder is stuck, find
the cause before you restart it. The usual causes are a hung test process and a dead
session. Kill a hung process and tell the builder. Restart a dead session with the same
model, and continue from its commits and uncommitted work. If a builder fails, carry on with the rest, provided at least
two remain, and record the dropout. Call `subagent_destroy` on each builder when it is
done.

## 3. Collect the evidence

Check each version yourself. Builders never supply evidence, and their own verification
files are claims for you to check. Run `scripts/arena checks` and do all your work
in the check worktrees it prints. Commit your check code there.

- Run the live checks with the version's own documented commands, unedited.
- For the comparison task, put the same task into every version and the baseline, commit
  that change on the check branch, and say so in the evidence.
- Run test suites under a timeout, and compare them with the baseline failures. Report
  tests that a version deleted.

For each criterion, write `.arena/<task>/evidence/<n>/<id>.md` in the format that
`scripts/arena verify` checks. The rest of the file is the evidence: test output, run
output, or a link to a Playwright screenshot saved next to it. Do not put secrets or
customer data in evidence. Write a fail plainly. `scripts/arena verify` must pass before
you go on.

## 4. The user picks

The user judges the versions from the pick page. Explain each finding with a diagram,
a short reason or annotated code, and link to raw evidence instead of pasting it.

First run `scripts/arena push`. The pick page links to the pushed branches. Open no
pull request.

Write `.arena/<task>/pick.html` with the `lavish-house-style` skill. Write in one
voice. You report what you checked, and you recommend. Put the recommendation first.
Open each section with its claim as the heading.

- A table of the pushed branches, with a GitHub compare link for each.
- A verdict grid. Each cell has the verdict, a one-line reason and a link to the
  evidence file.
- An architecture diagram for each version. It groups the modules by app and package
  and shows the calls between them. Colors mark each module as new, changed, unchanged,
  or old code that the version deleted or left standalone.
- A flow diagram for each version: one unit of work from entry to end.
- Code examples organized by question, such as "where does the service choose the
  behavior?". Show each version's answer with syntax highlighting, highlight the lines
  that answer the question, and end with a one-line takeaway. Never show code without
  saying what it proves.
- The API and data shapes side by side.
- What each version faked and what it left out.
- What to finish and what to borrow, each with the criterion it fixes.

Render the page in headless Chromium and look at the screenshots. Check that no text
leaves its box or diagram and that no line in a diagram crosses a box. Then open the
page with `lavish_open`.

The user names the winner and what to borrow from the others.

## 5. Finish the winner

Run `scripts/arena finish`. Rewrite each borrowed idea by hand to fit the winner's
design. Don't paste code across. Update `DESIGN.md`, and commit. Run every check again
into `.arena/<task>/evidence/final/`, and run `scripts/arena verify` with `final`.

## 6. Record the run

Write `.arena/<task>/result.html` and open it with `lavish_open`. It holds the request,
the criteria, each version's evidence and design, the pick, each borrowed idea and its
source, what was dropped and why, any dropouts, swapped models or contamination, the
final design, the final evidence, and the branch name. End the review with
`lavish_stop`.

When the user is done, run `scripts/arena cleanup`.

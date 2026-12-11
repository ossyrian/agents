---
name: no-prose
description: Audit the prose that agents read in a repo, such as AGENTS.md, CLAUDE.md, rules, skills and docs. Turn rules that a tool can check into checks, delete prose that adds nothing, and keep only prose that wins a blinded ablation.
disable-model-invocation: true
---

# No prose

Prose that agents read uses context on every run, drifts from the code, and is easy to
ignore. A check runs every time and fails when the rule breaks. Replace prose with
checks where you can. Keep the rest only when a test shows that it helps.

The scope is the repo root, or the files and directories that the user names.

## 1. Inventory and classify

1. List each file in scope that agents read as prose: `AGENTS.md`, `CLAUDE.md`,
   `.pi/SYSTEM.md`, `.pi/APPEND_SYSTEM.md`, skill directories such as `.pi/skills/**`
   and `.agents/skills/**`, and architecture or spec docs.
2. When you audit more than one file, record the byte size of each file and the total,
   before and after your edits.
3. Classify each claim, not each file:
   - **Restates the code.** The code, types, package scripts or an existing check
     already say it.
   - **Checkable.** A type, lint or test could enforce it.
   - **Judgment.** No tool can check it.

## 2. Enforce, then delete

1. Delete each claim that restates the code.
2. Turn each checkable claim into a check. Follow
   [encoding rules as checks](references/encoding-rules-as-checks.md), which makes you
   prove the check fails on a real violation before you delete the prose.
3. Keep each operational, security or policy rule until a real check enforces it and
   passes. Do not delete it because of a check that you only sketched.
4. Cut always-on files such as `AGENTS.md` and `CLAUDE.md` down to the short judgment
   rules that apply to every task. Move task-specific judgment to skills, which load on
   demand.

Stop here and reply briefly when no prose survives, or when you reviewed one short file
and only short guardrails survive. If the user asked only for an audit, end with one
line that points to step 3 for the prose that survived. Do not write out a plan that you
did not run.

## 3. Test the surviving prose

Follow [ablating agent instructions](references/ablating-agent-instructions.md) with
these three arms:

- **Full:** all current instructions, rules and skills.
- **Domain:** the domain instructions only.
- **Minimal:** the root file only, with no skills and no other docs.

## 4. Report and prune

1. Report a scorecard for each arm: median score, spread across replicates, probe pass
   rate, and bytes before and after.
2. List each doc, rule and skill that no run opened, each leak or blinding defect, and
   each case where extra text helped or hurt.
3. Delete each doc, rule or skill that fails the preregistered prune rule. Do not argue
   to keep prose that missed the bar.
4. Turn each failure that recurs across replicates into a check, not into new prose.

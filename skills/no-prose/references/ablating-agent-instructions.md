# Ablating agent instructions

Agents often do as well with less text. This test shows whether a set of instructions
changes the result enough to keep it. Scale the design to the decision. Skip it for
mechanical edits, and use only the controls that could change the verdict.

## 1. Preregister

Write these down before you run any arm. Do not change them after.

- **Arms.** The variants and a control. Each arm is a clean commit or worktree that
  differs only in the text under test. To find dead clauses in a multi-part edit, add a
  minimal-subset or leave-one-out arm.
- **Tasks.** One or two real tasks from the repo. Add a negative-control task when the
  text could trigger on unrelated work or bloat it.
- **Checks.** Deterministic checks first: tests, probes, builds and lints. Write a
  rubric of 3 to 6 criteria only for what a judge must score.
- **Prune rule.** For example: drop the larger text unless its median beats the smaller
  text by 2 points or more, with no probe regressions.
- **Exclusion rule.** What makes a run invalid, such as a crash or a leak.

Do not show the checks or the rubric to the candidates.

## 2. Blind the candidates

A candidate that knows it is in a test acts differently.

- Do not put words such as eval, experiment, rubric, judge, benchmark or candidate in
  any path, branch or prompt that a candidate sees.
- Write the prompt as a user would. State the goal, not the experiment.
- Do not ask the candidate which skills or files it used. Ask for design notes in
  general if you need them.
- Do not tell the candidate that other candidates exist.

## 3. Run

1. Run one pilot of the control arm. If it passes or fails every check, the task cannot
   tell the arms apart. Pick a harder or easier task.
2. Run each arm as a fresh agent session with no memory of this conversation, in its own
   worktree. Use the same prompt and model in each (task, arm) cell.
3. Run 3 replicates per cell. Call a gap inconclusive when it is within the spread.

## 4. Audit the transcripts

Trust transcripts, not what a candidate says it did.

- Record the files that each run opened. Keep them apart from files that were only in
  its system prompt.
- Confirm that each variant run opened the text under test. A run that never opened it
  tests nothing.
- Flag each read across arms: git history, sibling branches or worktrees, or the output
  of other runs.
- Read only the transcripts of runs in this experiment. Do not search the transcripts of
  unrelated projects.
- When runs drop out or do not follow the setup, report totals over all runs first, then
  the subset that followed the setup.

## 5. Grade blind

1. Strip branch names, commit SHAs, agent notes and model names from diffs and
   artifacts. Give each output a neutral label.
2. Run the deterministic checks. If they decide the result, skip the judge.
3. Otherwise, use one judge model from a vendor other than the candidates' vendor. The
   judge sees the labeled outputs and the rubric only, and scores all outputs in one
   pass on one scale.
4. For pairwise judging, run two passes with A and B swapped, and count a flip as a tie.
   Check whether the winner is only longer.
5. Read every output yourself. When you disagree with the judge, decide whether the
   rubric is unclear or the judge is biased, and say which.
6. When the output is prose or judgment, give the user blinded pairs from the control
   and the variant, so the user can judge quality directly.

## 6. Report

- The arms, tasks, checks, rubric and prune rule.
- A scorecard per arm: median, spread, probe pass rate, and size of the text in bytes.
- Notes per run, with the files it opened and any leak.
- The judge's verdict, if a judge ran, and where you disagree with it.
- The verdict from the prune rule: keep, trim or delete.

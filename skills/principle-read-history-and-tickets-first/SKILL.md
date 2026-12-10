---
name: principle-read-history-and-tickets-first
description: Use before a change that is not trivial, and whenever a ticket ID appears in the request, a branch, a commit or a PR. Read the commit history, PRs and tickets to learn what the owners chose, rejected and plan, and check that what you build on is not being retired.
user-invocable: false
---

# Read the history and tickets first

The current file does not always show the pattern. The history and the tickets show what
the owners chose, what they rejected, and where the system is going. Check these sources
before you decide:

1. **The commit history of the code that you change.**
   - `git log --oneline -- <path>` and `git log -p -S '<symbol>'` show how the code got
     its shape.
   - `git blame -w <file>`, then `git show <sha>`, show why a line exists. Read the
     commit message and its PR: `gh pr list --search <sha> --state merged`, then
     `gh pr view <n>`.
   - Recent refactors show where the owners are taking the code. Repeated patches to one
     area show a model that does not fit.
   - Reverts and "remove X" commits show what the owners already tried and rejected.
2. **The ticket tracker, when a ticket is in play.** If a ticket ID appears in the
   request, a branch name, a commit or a PR, read the ticket and its comments. Then
   search the tracker for the feature or component. Look for a project that retires it,
   a parent ticket with the real plan, or duplicates that already tried your fix. Use
   the tool that the session has: MCP, CLI or API. If the session has none, say so. Do
   not skip the step silently.
3. **The PRs and review threads around the code.** Run
   `gh pr list --search '<path or symbol>'`. Review comments from the owners often state
   the rule more clearly than any doc.
4. **Whether the code that you build on is still in use.** Check that nobody is retiring
   the feature, field or tool.

Stop when you can name the pattern and the direction, with evidence. Cite the evidence
in your plan. For example: "`foo.py` moved to the options pattern in `abc123`. I follow
it." If the history and the tickets disagree, or do not answer the question, take the
reading that is easiest to undo. Name the conflict in your report.

Skip this research for a tiny change, such as a typo, a rename or a one-line config
value.

## Self-check

- [ ] I checked the commit history, and the ticket tracker if a ticket is in play, for
      what "good" means here.

## Example case

- **Building on a retiring feature.** A change wired success policies into step status
  while the team was retiring success policies. A search of the ticket tracker would
  have found the retirement project.

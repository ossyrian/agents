---
name: no-repeats
description: Turn the user's corrections in this session into structure, types and checks, so that the next agent cannot repeat the mistakes. Each rule comes from the user's words, fails on the session's bad code, and survives Rules Lawyer, a subagent that hunts for loopholes and overreach.
disable-model-invocation: true
---

# No repeats

The user corrected you in this session. The next agent starts without this session, and
it will make the same mistakes. Change the repo so that it cannot, or so that the
mistake fails a check whose error names the fix.

You will want to write rules that are too narrow, too broad, or yours and not the
user's. Each step below guards against one of these.

## 1. Collect the corrections

Read the user's messages in this session. Collect each one that corrects code or design:
a review comment, "that's wrong", "I said X", or an undo. Skip instructions about the
task itself, such as where to send a message. A correction about how you work, not about
the repo, belongs to `reflect`.

For each correction, record:

- the user's words, quoted;
- the bad code, as a commit or a diff that you can recreate;
- what the user wanted instead.

Intent comes only from the user. Do not add a rule for a mistake that the user did not
correct, or for a preference that you inferred. A subagent's review counts only where
the user endorsed it.

## 2. State each intent, then stop

Group the corrections that share one intent. Write each intent as one sentence that
stays true after the next feature of the same kind, such as a second implementation or a
second capability. Test the sentence on that feature. If it names a thing from this
session, such as a vendor, a field or one implementation, it describes the instance and
not the class. Rewrite it, unless the user's rule is about that name.

Reply with a table: the intent, the quotes it comes from, the bad commits, and the
mechanism that you plan in step 3. Name each file outside the session's diff that a
structural change would touch. Stop, and let the user confirm or correct the intents.
Skip the wait only when the user already told you to go ahead.

## 3. Pick the mechanism

Use the first one that works:

1. **Structure.** Make the wrong code unreachable. Give shared code one entry point.
   Build it from parts that are each typed by a shared interface. Make packages private,
   so that a wrong import fails. Replace lists that are kept in sync by hand with one
   source of truth. Delete the old way.
2. **Types,** so that the bad state cannot be written.
3. **A lint rule** in the repo's linter, or in ast-grep for a pattern that the linter
   cannot express.
4. **A test** of behavior or of layout.

A linter reads one file at a time. It cannot see that a file is missing, or that a field
in shared code makes sense for only one caller. When the intent is "Y needs an X", make
Y unreachable except through X, with structure and types.

Before you add a check, search the repo's checks for one that covers the same code.
Extend it, so that no violation is reported twice. If an existing check led to the
mistake, for example its error made you delete what the user wanted, fix that check.

For the error text, where the check goes, and how to limit it to new code, follow
`../no-prose/references/encoding-rules-as-checks.md` and step 3 of
`../correct/SKILL.md`.

## 4. Build and prove

Build each mechanism. Then, for each intent:

1. Check out or recreate each bad commit from step 1. Run the check, and see it fail
   with an error that names the fix.
2. Run the check on the current tree, and see it pass.

If a bad commit still passes, the intent is not enforced. Do not call it covered.

## 5. Send in Rules Lawyer

1. Run `../no-comments/scripts/snapshot` in the repo, and keep the tree id as `before`.
   Call `agent_spawn` with `label: rules-lawyer`, `systemPrompt` set to the absolute
   path of `references/rules-lawyer.md` in this skill's directory, and this task: the
   repo path, each intent with its quotes, the bad commits, and each check with the
   command that runs it. Do not restate its rules. End your turn. Its report wakes you.
2. Run the snapshot again as `after`. If `git diff <before> <after>` is not empty,
   restore the tree from `before` and treat the report as failed.
3. Run each probe in the report yourself. Drop the findings that you cannot reproduce.
   Then fix each kind of finding:
   - **Loophole:** widen the mechanism. If you cannot, the intent is only partly
     enforced. Name the gap.
   - **Overreach:** narrow the check. A check that blocks the intended pattern is worse
     than no check.
   - **Bad advice:** rewrite the error so that the shortest fix is the right one.
   - **Duplicate:** delete one of the two checks.
4. Spawn it once more on the changed checks. Report what is left after the second round
   as open.

## 6. Commit and report

Make one commit for each intent, with its check and the code change that the check
needs. Rerun step 4 after the last edit.

For each intent, reply with:

- the intent, and the user's words;
- the mechanism, and why a higher one did not work;
- the bad commits that now fail, with the error;
- what it does not catch, in one plain sentence. Do not hedge. Do not sell a mechanism
  for more than it catches. If you can close a gap, close it before you reply.

Then list the intents that no mechanism can enforce. For each one, offer one sentence
for the repo's `AGENTS.md`, and let the user decide. Name each intent that holds in more
than one repo as a candidate personal rule.

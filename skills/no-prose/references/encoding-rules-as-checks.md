# Encoding rules as checks

An agent can skip a sentence. It cannot skip a failing check. When a tool can check a
rule, the check is the rule.

## Pick the check

Use the first one that fits:

1. **Type or API shape.** Make the wrong code fail to compile, or impossible to write.
   For example, a branded type, a required argument, or deleting the old function.
2. **Lint.** A rule in the repo's linter, or an ast-grep rule for a pattern that the
   linter cannot express.
3. **Test.** A test of behavior, or an architecture test of imports and layout.
4. **Script or hook.** A pre-commit hook, a CI step or a runtime assertion, for rules
   that the others cannot reach.

Put the check where the repo already runs its checks. Put personal rules that hold in
every repo in the skills repo's `rules/`.

## Make the error teach

The error message is now the instruction. Name the fix, not only the fault.

- Bad: `Do not use requests.`
- Good: `Use the httpx client from app.http instead of requests.`

## Prove it, then delete the prose

1. Write code that breaks the rule. Run the check and see it fail with your message.
2. Run the check on the repo. Fix the existing violations, or limit the check to new
   code if the user agrees.
3. Delete the prose that the check replaces. Do not keep both, because they drift apart.

Keep an operational, security or policy rule as prose until a real check enforces it and
passes.

## When no tool can check it

Keep the prose, and make it work:

- Put it where the agent reads it at the right time. Use a skill or a path-scoped rule,
  not an always-on root file, unless the rule applies to every task.
- State the rule in one sentence. Add one short example of the failure.

---
name: principle-make-code-easy-to-follow
description: Use when you write or review code that is hard to follow, gives a name a second value, nests branches or ternaries, or adds a helper or wrapper. Cut the layers between a question and its answer, and the state that a reader must hold in their head.
user-invocable: false
---

# Make code easy to follow

Code is hard to follow for two reasons: there are many layers between a question and its
answer, or the reader must keep a lot of state in their head. The test: can a new reader
answer "where does X come from?" and "what can change X?" in 30 seconds? If not, cut
layers or cut state.

## Give each value one name

Give each value its own name. When a value has several cases, write a small function
that returns each case.

```typescript
function resolveStatus(raw: string | undefined, results: Result[]): string {
  if (raw) return raw;
  if (results.length === 0) return "waiting";
  return results.some((r) => r.type === "result") ? "complete" : "running";
}
```

## Keep state small

- **Return a result instead of changing an argument.** Change a local variable when that
  reads best, such as a list built in a loop.
- **Avoid shared mutable state.** When you need some (a cache, a connection), keep it
  small, named, and in one place.
- **Derive a value instead of keeping two copies in sync.** A second boolean that must
  match the first is a bug that has not happened yet.

## Match function length to complexity

There is no line limit. Ask whether the function does too much for its length.

- **Long and flat is fine.** A 60-line config builder or field-by-field mapper reads top
  to bottom. Splitting it spreads one idea over several places.
- **Short and dense is the problem.** Nested branches and mixed concerns are too much
  even at 20 lines. Split the function by responsibility, into steps with domain names.

## Extract helpers sparingly

Extract a helper only when:

1. it is reused, or
2. naming a chunk makes a long, multi-step caller readable.

Bad: one caller, one comparison.

```typescript
function hasNoStepRun(run: Run): boolean {
  return run.stepRunId == null;
}
```

Good: named steps make a long function readable.

```typescript
async function onboardCustomer(signup: Signup): Promise<Account> {
  const account = await createAccount(signup);
  await provisionWorkspace(account);
  await sendWelcomeSequence(account);
  return account;
}
```

A layer that only forwards adds a jump and nothing else. Inline a wrapper with one
caller, an adapter with no second implementation, and a method that only calls another
with the same arguments. Keep one only when a framework needs that callsite.

## Self-check

- [ ] Each function's length matches its complexity.
- [ ] Each helper is reused, or makes its caller clearer.

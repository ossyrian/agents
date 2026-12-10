---
name: writing-maintainable-code
description: Use when you write or review code in any language. It covers decisions and I/O, config, function length, helpers, names, files, failures, and cross-service contracts.
user-invocable: false
---

# Writing Maintainable Code

Language-agnostic rules for how code reads and behaves. They cover how to write a
change, not whether to make it. Decide first whether to add, rework or remove code.

Slop teaches the next LLM to write more slop. Several bad examples below were
copy-pasted into three or four files after the first one set the pattern. Every rule has
one goal: **the codebase stays cheap to read and change.**

## Rules that the checks enforce

In Python, `validating-python` checks these rules while you edit and when you commit. In
a language that has no validation skill yet, follow them by hand.

- Return early instead of nesting a whole body in an `if`.
- Read environment variables only in a settings or config module.
- Branch on a setting, not on the name of the environment.
- Name no module `utils`, `helpers`, `common` or `misc`, and commit no scratch files.
- Write no empty `except`, and no `except` that catches every error.
- Write no code comments. Silence no lint, format or type check.
- Write no retry loops. Use a retry library or the client's retries.

## Self-check

Run this before you report done. These are the rules that no tool checks.

- [ ] Decisions are in functions that take inputs and return a result. I/O is in a thin
      outer layer.
- [ ] Config is read once, at the edge, and passed in.
- [ ] Values written once are never reassigned.
- [ ] Each function's length matches its complexity.
- [ ] Each helper is reused, or makes its caller clearer.
- [ ] I reused existing helpers, constants and enums instead of copying them.
- [ ] Names are domain words, not mechanics or jargon. New file names match their
      siblings.
- [ ] No failure looks like success.
- [ ] Wire-contract changes are safe in either deploy order.

## Bind once

Do not reassign a name, except for real accumulation, such as a list built in a loop or
a running total. When a value has several cases, a small function that returns each
case beats reassignment or a nested ternary.

```typescript
function resolveStatus(raw: string | undefined, results: Result[]): string {
  if (raw) return raw;
  if (results.length === 0) return "waiting";
  return results.some((r) => r.type === "result") ? "complete" : "running";
}
```

## Function length

There is no line limit. The question is whether the function does too much for its
length.

- **Long and flat is fine.** A 60-line config builder or field-by-field mapper reads top
  to bottom. Splitting it only scatters one idea.
- **Short and dense is the problem.** Nested branches and braided concerns are too much
  even at 20 lines. Split by responsibility, into steps with domain names.

## Keep decisions apart from I/O

Put the logic that decides in functions that take inputs and return a result. Put I/O
(network, disk, clock, randomness) in a thin outer layer that fetches, calls those
functions, and stores the result. A function that decides is then easy to read, reuse
and test, because it needs no setup.

- **Pass in what a decision needs,** including the current time and any random value. Do
  not fetch it from inside.
- **Return a result instead of changing an argument.** Change a local variable when that
  reads best, such as a list built in a loop.
- **Avoid shared mutable state.** When you need some (a cache, a connection), keep it
  small, named, and in one place.
- **Let rules be data when they are uniform.** A table or a map of rules is easier to
  extend and test than a chain of `if` branches. Use branches, or `match` and `switch`,
  when the cases differ in kind.
- **Use the language's own tools.** Model the domain with its types, such as a struct,
  record, enum, dataclass or class, whichever fits and whichever the codebase already
  uses. A plain loop often beats a clever `reduce`.

Bad: fetching, deciding and saving are tangled, and the function changes what it
fetched.

```typescript
async function closeInvoice(id: string): Promise<void> {
  const invoice = await db.invoices.get(id);
  let total = 0;
  for (const line of invoice.lines) total += line.cents * line.quantity;
  if (invoice.customer.tier === "gold") total = Math.round(total * 0.9);
  invoice.totalCents = total;
  invoice.closedAt = new Date();
  await db.invoices.save(invoice);
}
```

Good: one function decides, and a thin shell does the I/O.

```typescript
const DISCOUNT_PERCENT_BY_TIER: Record<Tier, number> = { standard: 0, gold: 10 };

function priceInvoice(invoice: Invoice, closedAt: Date): Invoice {
  const subtotal = invoice.lines.reduce((sum, l) => sum + l.cents * l.quantity, 0);
  const discount = DISCOUNT_PERCENT_BY_TIER[invoice.customer.tier];
  const totalCents = Math.round((subtotal * (100 - discount)) / 100);
  return { ...invoice, totalCents, closedAt };
}

async function closeInvoice(id: string): Promise<void> {
  const invoice = await db.invoices.get(id);
  await db.invoices.save(priceInvoice(invoice, new Date()));
}
```

If a function is hard to call without special setup, its shape is wrong. Move the I/O
out and pass the inputs in.

## Config, not code

When a value must differ between deploys, control it with config instead of code.
Anyone can then change it without a code change or a rebuild.

- **Config is anything that varies by deploy:** URLs, credentials, timeouts, limits,
  feature flags and resource names.
- **Read config once, at the edge.** Parse and validate it at startup into one typed
  object. Pass that object, or the part that a unit needs, down as an argument.
- **Fail fast on missing or invalid config.** A required value that is absent stops the
  process at startup, with a message that names the value. It does not fall back to a
  guess.
- **Defaults live in one place,** next to the parsing.
- **No secrets or per-environment files in the repo.** The code is the same in every
  environment, and only the config changes.

```typescript
type Config = { readonly retryLimit: number };

function loadConfig(env: Record<string, string | undefined>): Config {
  const retryLimit = Number.parseInt(env.RETRY_LIMIT ?? "3", 10);
  if (!Number.isInteger(retryLimit) || retryLimit < 1) {
    throw new Error(`invalid config: RETRY_LIMIT=${env.RETRY_LIMIT}`);
  }
  return { retryLimit };
}
```

Other 12-factor habits that affect code:

- **Stateless processes.** Keep state that must outlive a request in a database or
  cache, not in memory or on local disk.
- **Logs go to stdout** as a stream of events. The code does not manage log files.
- **Fast start and clean stop.** Handle the shutdown signal, finish in-flight work, and
  release resources.

## Helpers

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

**No pass-through wrappers.** A method whose body only calls another method with the
same arguments adds a jump and nothing else. Keep one only if a framework needs that
callsite.

**Reuse the existing helper, constant or enum.** Before you write one, search for the
value and the concept. If one exists, import it. If one is close, extend it or derive
from it. A second copy is a second source of truth, and it goes wrong the day the first
one changes.

## Naming

**Name the domain, not the mechanism.** `handle`, `dispatch`, `process`, `doX` and
`manager` are wrong for one specific action. Name the action: `assignQueueItem`, not
`handle`.

**Name what a class is.** Not everything is a Manager, Wrapper, Factory or Handler. If
its docstring already says "store", "facade" or "envelope", use that word.

| Bad                                                           | Good                     |
| ------------------------------------------------------------- | ------------------------ |
| `ChatConversationManager` (only database reads and writes)    | `ConversationStore`      |
| `AccountWrapper` (has `unwrap()`)                             | `AccountEnvelope`        |
| `TokenManager` (acquires, refreshes)                          | `TokenProvider`          |
| `WorkItemHandler` (fetches from a helpdesk API)               | `HelpdeskWorkItemSource` |

**Give a variable one meaning.** A short name is fine when its scope says what it holds:
`o` in `for o in orders`. Name it fully when a reader could mistake it, and never let one
name hold two things.

## Files

Match the sibling pattern. A new file in a directory of `kebab-case.ts` services is a
`kebab-case.ts` service. If the pattern is unclear, confirm the name and place with the
user.

## Failures must look like failures

- **A catch-all or fallback logs or counts itself,** with the ids that find the case:
  customer, run, tenant, or the failing input.
- **"Did nothing" is not "OK".** Report how many items you processed.
- **Failures that matter propagate.** Catch only what you can handle here.
- **Transient and persistent failures differ.** A retry that recovers can log a warning.
  Anything that stays broken logs an error or emits a metric that someone watches.

Good: the sync fails when records fail, and says which ones.

```typescript
const failed: string[] = [];
for (const record of records) {
  try {
    await push(record);
  } catch (error) {
    logger.error("push failed", { customerId: record.customerId, recordId: record.id, error });
    failed.push(record.id);
  }
}
if (failed.length > 0) {
  throw new SyncIncompleteError(`${failed.length} of ${records.length} records failed`);
}
```

Do not log the error when the failing input could hold a secret. Exception text often
carries the value.

## Wire contracts: safe in either deploy order

A change to anything that another service reads (API response, queue message, event,
stored JSON) must work whichever side deploys first.

- **Additive only.** Add optional fields. To remove a field, stop reading it everywhere,
  deploy, and then stop writing it.
- **Readers tolerate the unknown.** New readers handle a missing field. Old readers
  ignore new fields.
- **Bump the schema version when you add fields** to a versioned contract. For a
  published event schema, add a new version instead of editing it.
- **Check the deploy order.** A change that is safe only if the API deploys before the
  worker breaks during the window between them.

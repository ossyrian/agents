---
name: principle-keep-io-and-config-at-the-edges
description: Use when you write code that reads config, environment variables, requests, files or external APIs, or that fetches, decides and stores. Parse and validate data where it enters, keep decisions in functions without I/O, and read config once at the edge.
user-invocable: false
---

# Keep I/O and config at the edges

Data enters the system at a boundary: config, CLI arguments, requests, files, database
rows and the responses of external APIs. Parse it there into domain types, and handle
its errors there. Inside, trust the types. Do not validate the same data again.

## Keep decisions apart from I/O

Put the logic that decides in functions that take inputs and return a result. Put I/O
(network, disk, clock, randomness) in a thin outer layer that fetches, calls those
functions, and stores the result. A function that decides is then easy to read, reuse
and test, because it needs no setup.

- **Pass in what a decision needs,** including the current time and any random value. Do
  not fetch it from inside.
- **Let rules be data when they are uniform.** A table or a map of rules is easier to
  extend and test than a chain of `if` branches. Use branches, or `match` and `switch`,
  when the cases differ in kind.
- **Use the language's own tools.** Model the domain with its types, such as a struct,
  record, enum, dataclass or class, whichever fits and whichever the codebase already
  uses. A plain loop is often clearer than a clever `reduce`.

Bad: one function fetches, decides and saves, and it changes what it fetched.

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

When a value must differ between deploys, control it with config instead of code. Anyone
can then change it without a code change or a rebuild.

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

## Self-check

- [ ] Decisions are in functions that take inputs and return a result. I/O is in a thin
      outer layer.
- [ ] Config is read once, at the edge, and passed in.

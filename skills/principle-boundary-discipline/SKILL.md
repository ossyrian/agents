---
name: principle-boundary-discipline
description: Apply when you write validation, error handling, config loading or framework adapters. Put the checks at system boundaries (CLI, config, network, external APIs), trust internal types, and keep business logic in pure functions.
---

# Boundary discipline

Validate, narrow types and handle errors where data crosses a system boundary: CLI
arguments, config, environment variables, files, the network and external APIs. Parse
raw data into domain types at the boundary. Inside, trust the types: do not validate the
same data again, and do not add redundant nil checks. Keep transport and framework types
out of the public surface.

Business logic lives in pure functions with no framework dependencies. Pass in what a
decision needs, including the current time and any random value. The shell that fetches,
calls those functions and stores the result is thin.

Two tests:

- Is this data crossing a boundary now? If not, the validation is redundant.
- Can this be a pure function that the shell calls? If yes, extract it.

## Config is a boundary

When a value must differ between deploys, make it config, not code: URLs, credentials,
timeouts, limits, feature flags and resource names.

- **Read config once, at startup,** into one typed object. Pass that object, or the part
  that a unit needs, down as an argument.
- **Fail fast on missing or invalid config,** with a message that names the value. Do
  not fall back to a guess.
- **Keep defaults in one place,** next to the parsing.
- **Do not branch on the environment name,** and keep secrets and per-environment files
  out of the repo.

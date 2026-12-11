---
name: principle-twelve-factor
description: Apply when you write or change a service, worker, job or CLI that gets deployed. Keep the code the same in every environment, keep processes stateless and disposable, and send logs to stdout, as in the Twelve-Factor App.
---

# Twelve-factor

The [Twelve-Factor App](https://12factor.net) holds in every language. The code is the
same in every deploy. Only the config and the attached resources change.

## Code and dependencies

- **One codebase, many deploys.** Do not fork the code per environment. Shared code is a
  library, not a copy.
- **Declare every dependency** in the manifest and the lockfile. Do not rely on a tool
  that happens to be on the machine.

## Config and resources

- **Config is anything that varies by deploy:** URLs, credentials, timeouts, limits,
  feature flags and resource names. Read it from the environment. For how to read it,
  see `principle-boundary-discipline`.
- **Backing services are attached resources.** A database, queue, cache or external API
  is a URL or a handle from config. Swapping a local one for a managed one is a config
  change, not a code change.
- **No secrets or per-environment files in the repo,** and no branches on the
  environment name.

## Processes

- **Stateless processes.** Keep state that must outlive a request in a database, cache
  or object store, not in memory or on local disk. Any instance can serve any request.
- **Scale out with more processes,** not with a bigger one. Split work by process type,
  such as web and worker.
- **Disposable processes.** Start fast. On the shutdown signal, stop taking work, finish
  or return the work in flight, and release resources. A job that is cut off must be
  safe to run again.
- **Bind a port** from config, and export the service over it. Do not depend on a server
  that is injected at runtime.

## Build, run and operate

- **Separate build, release and run.** A build makes one artifact. A release is that
  artifact plus config. Do not patch code at runtime.
- **Keep development and production alike.** Use the same kinds of backing services
  locally, such as Postgres and not SQLite in place of Postgres.
- **Logs are a stream of events on stdout.** The code does not open, rotate or route log
  files. The platform does.
- **Admin tasks are one-off processes** from the same codebase and release, such as a
  migration or a backfill, not a script on someone's laptop.

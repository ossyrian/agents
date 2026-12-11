# Rules

How I write code, as checks. They apply in every repo as suggestions, beside the repo's
own checks, and never block. Where a repo configures Ruff, ty or oxlint, the repo's
settings win.

Tau mounts this directory at `/opt/tau/rules`. Elsewhere, `../sync-rules` links it into
`~/.pi/agent/rules`. `tau-rules` runs the rules in the editor and on commit.

| Tool     | File                           |
| -------- | ------------------------------ |
| ast-grep | `ast-grep/<language>-<id>.yml` |
| Ruff     | `ruff/ruff.toml`               |
| ty       | `ty/ty.toml`                   |
| oxlint   | `oxlint/oxlintrc.json`         |

## Add a rule

A rule here describes how I write code in general. Put a rule that fits one repo in that
repo's own config.

Check each rule once. For TypeScript, look for the rule in oxlint first, with
`oxlint --rules`. An oxlint rule can use types. A repo can turn it off by name. Write an
ast-grep rule only when oxlint has no rule, or when its rule cannot state the exception
you want. Then turn the oxlint rule off, and name the ast-grep rule as the reason.

- **ast-grep.** Each `.yml` file in `ast-grep/` is one rule. Start the file name with
  its language. Start each `files` and `ignores` glob with `**/`, because the editor
  matches globs against paths from the filesystem root and the commit hook matches them
  against paths from the repo root. Set `severity: warning`. Write a message that names
  the fix, not only the fault.
- **TypeScript.** An ast-grep rule runs on one grammar, and `typescript` does not parse
  `.tsx` files. So each `typescript-*.yml` file holds the rule twice, split by `---`:
  once with `language: typescript`, and once with `language: tsx` and `.tsx` in its
  globs. Change both copies.
- **Ruff.** Give each ignore a reason. Start each glob with `/**/`, because Ruff
  resolves a relative glob against this directory, not against the repo.
- **ty.** Edit `ty/ty.toml`.
- **oxlint.** Edit `oxlint/oxlintrc.json`. Give each rule you turn off a reason. Turn on
  `restriction` rules one at a time. That category bans language features, and some of
  its rules contradict each other. For an exception by path, add an `overrides` entry.
  To skip files, such as generated code, add them to `ignorePatterns`. oxlint applies
  `ignorePatterns` only to files in this directory. In other repos, `tau-rules` turns
  every rule off for those files. Start each glob with `**/`.

Test a rule against code that breaks it and against code that does not:

```sh
ast-grep scan --inline-rules "$(cat ast-grep/<file>.yml)" <path>
ruff check --no-cache --config ruff/ruff.toml <path>
ty check --config-file ty/ty.toml <path>
oxlint -c oxlint/oxlintrc.json --disable-nested-config <path>
```

A change applies to the next commit at once, and to the editor in a new Pi session or
after `/reload`.

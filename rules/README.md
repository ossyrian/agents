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

- **ast-grep.** Each `.yml` file in `ast-grep/` is one rule. Start the file name with
  its language. Start each `files` and `ignores` glob with `**/`, because the editor
  matches globs against paths from the filesystem root and the commit hook matches them
  against paths from the repo root. Set `severity: warning`. Write a message that names
  the fix, not only the fault.
- **Ruff.** Give each ignore a reason. Start each glob with `/**/`, because Ruff
  resolves a relative glob against this directory, not against the repo.
- **ty.** Edit `ty/ty.toml`.
- **oxlint.** Edit `oxlint/oxlintrc.json`. Give each rule you turn off a reason. Turn on
  a rule from the `restriction` category by name, not the whole category: its rules ban
  language features and contradict each other.

Test a rule against code that breaks it and against code that does not:

```sh
ast-grep scan --inline-rules "$(cat ast-grep/<file>.yml)" <path>
ruff check --no-cache --config ruff/ruff.toml <path>
ty check --config-file ty/ty.toml <path>
oxlint -c oxlint/oxlintrc.json --disable-nested-config <path>
```

A change applies to the next commit at once, and to the editor in a new Pi session or
after `/reload`.

---
name: validating-python
description: The user's personal Python rules, which Ruff, ty and ast-grep report as suggestions in every repo, beside the repo's own checks. Use when a rules-ruff, rules-ty or rules-ast-grep warning appears, when a commit prints "tau rules:" suggestions, or when you add or change a personal rule.
user-invocable: false
---

# Validating Python

The personal rules are how the user writes code. They are suggestions that apply in
every repo, beside the repo's own checks. They never block anything.

- **While you edit.** The language servers `rules-ruff`, `rules-ty` and
  `rules-ast-grep` report findings as warnings after each edit.
- **When you commit.** After the repo's own hook passes, the commit hook prints the
  personal findings on the lines that the commit changes. The commit goes through.

The repo wins a conflict. Where the repo configures Ruff or ty, its settings replace
the personal ones: a rule that it turns off stays off, and its per-file ignores and
plugin options apply. So a finding from the personal rules does not conflict with the
repo's config.

## When the personal rules report a finding

- Apply it. Treat it like a review comment from the user.
- Skip it only when it conflicts with the repo's own conventions, such as the pattern
  that sibling code follows. Say which findings you skipped, and why.
- Do not silence a finding. Code comments are banned, so `# type: ignore`,
  `# ty: ignore` and `# ast-grep-ignore` are not allowed.
- If the commit says that ty skipped a project because it has no `.venv`, run `uv sync`
  in that project.

## Change a rule

The rules live in the `rules/` directory of the skills repo, one directory for each
tool. Tau mounts that directory at `/opt/tau/rules`. A change applies to the next
commit at once, and to the editor in a new Pi session or after `/reload`.

| Tool     | File               |
| -------- | ------------------ |
| ast-grep | `ast-grep/<id>.yml` |
| Ruff     | `ruff/ruff.toml`   |
| ty       | `ty/ty.toml`       |

A personal rule describes how the user writes code in general. Put a rule that fits
one repo in that repo's own config.

- **ast-grep.** Each `.yml` file in `ast-grep/` is one rule. Start each `files` and
  `ignores` glob with `**/`. The language server matches globs against paths from `/`,
  and the commit hook matches them against paths from the repo root. Write a message
  that names the fix, not only the fault.
- **Ruff.** Give each ignore a reason. Start each glob with `/**/`, because Ruff
  resolves a relative glob against the config's directory, not against the repo.

Test a rule against code that breaks it and against code that does not:

```sh
ast-grep scan --inline-rules "$(cat rules/ast-grep/<id>.yml)" <path>
ruff check --no-cache --config rules/ruff/ruff.toml <path>
ty check --config-file rules/ty/ty.toml <path>
```

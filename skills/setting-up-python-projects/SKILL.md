---
name: setting-up-python-projects
description: Sets up a new Python project with uv, a src layout, Ruff for formatting and linting, ty for type checking, ast-grep for project rules, pre-commit hooks and pytest. Use when you create a new Python project or package from scratch.
user-invocable: false
---

# Setting Up Python Projects

This skill is for new projects. To add tooling to an existing project, copy only the
files that it lacks, and follow the conventions that it already has.

## Defaults

| Concern         | Default                                                                         |
| --------------- | ------------------------------------------------------------------------------- |
| Package manager | `uv`, always. Never `pip` or `poetry`. Commit `uv.lock`                         |
| Layout          | `src/<package>/`                                                                |
| Python version  | 3.14, unless the user names one                                                 |
| Formatting      | `ruff format`                                                                   |
| Linting         | `ruff check`, with every rule on and a reason for each rule turned off          |
| Type checking   | `ty`, with every rule as an error and `# type: ignore` not respected           |
| Project rules   | `ast-grep`, with rules in `.ast-grep/rules/`                                    |
| Hooks           | `pre-commit`, with one local hook for each tool                                 |
| Tests           | `pytest`                                                                        |

## Steps

1. **Look for conventions first.** Check the parent workspace, sibling projects and any
   rules that the user gave. If they use other tools, follow them, and take only the
   parts of this skill that do not conflict.
2. **Create the project and copy the templates.** Run `git init`, then copy everything
   in this skill's `templates/` directory into the project root, including the dotfiles.
3. **Rename the placeholders.**
   - Rename `src/my_project/` to `src/<package>/` (underscores).
   - In `pyproject.toml`, set `name` (hyphens) and the `[project.scripts]` entry.
   - In `tests/test_smoke.py`, change the import and the script name.
4. **Install.** Run `uv sync`. It writes `uv.lock`.
5. **Check.** Run `git add -A`, then `uv run pre-commit run --all-files` and
   `uv run pytest`. Both must pass before you report done. Quote their output.

Outside Tau, also run `uv run pre-commit install`. In Tau, the commit hook runs the
project's `.pre-commit-config.yaml` without it.

## Templates

| File                         | Purpose                                                                   |
| ---------------------------- | ------------------------------------------------------------------------- |
| `pyproject.toml`             | Project metadata, the `dev` dependency group, and the Ruff and ty config  |
| `.pre-commit-config.yaml`    | `ruff format`, `ruff check --fix`, `ty check` and `ast-grep scan`        |
| `sgconfig.yml`               | Points ast-grep at `.ast-grep/rules/`                                     |
| `.ast-grep/rules/.gitkeep`   | Keeps the rules directory, which ast-grep needs even when it is empty     |
| `.python-version`            | The Python version that `uv` uses                                         |
| `.gitignore`                 | Caches, the virtual environment, and `.env` files                         |
| `README.md`                  | A title. Replace it                                                       |
| `src/my_project/__init__.py` | `greet`, and a `main` entry point that prints a greeting                  |
| `src/my_project/py.typed`    | Marks the package as typed                                                |
| `tests/test_smoke.py`        | The default tests, described below                                       |

## Default tests

- **The entry point runs.** The test loads the console script from the installed
  package, runs it, and expects the exact output.
- **The behavior is a table.** One `parametrize` table covers `greet`. Add a row for
  each new case.

Replace `greet` with the project's real first behavior. Do not add coverage thresholds
or tests that read back a config value.

## Project rules

Add an ast-grep rule to `.ast-grep/rules/` when the project has a standard that a tool
can check, such as which module may create a client. Write a message that names the
fix. Rules that hold in every repo belong in the personal rules instead. See
`validating-python`.

## Self-check

- [ ] `uv` is the only package manager, and `uv.lock` exists.
- [ ] `.python-version` and `requires-python` name the same version.
- [ ] No placeholder (`my_project`, `my-project`) remains.
- [ ] `uv run pre-commit run --all-files` and `uv run pytest` pass, and I ran them after
      my last edit.

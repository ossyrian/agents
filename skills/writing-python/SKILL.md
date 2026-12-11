---
name: writing-python
description: Python best practices. Use when you read, write or review a .py file.
---

# Writing Python

Apply `principle-boundary-discipline`, `principle-minimize-reader-load`,
`principle-model-the-domain` and `principle-twelve-factor` first. Where a rule names a
check, the personal rules report it while you edit and when you commit. A rule with no
check depends on you.

## Always

| Rule                  | Summary                                                                                                                                                                                                                                                                     |
| --------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Full annotations      | Annotate every parameter and every return type, including `-> None`. Check: Ruff `ANN001`, `ANN201`, `ANN202`; ty.                                                                                                                                                          |
| Modern type syntax    | `str \| None` and `list[str]`, not `Optional` and `List`. Check: Ruff `UP006`, `UP007`, `UP035`, `UP045`.                                                                                                                                                                   |
| Semantic exceptions   | Raise an exception that names the problem when a caller could handle it in its own way. A generic one, such as `ValueError`, only for a generic case. Check: Ruff `TRY002`, partly.                                                                                         |
| Framework exceptions  | Use the framework's exception when one fits, such as Django's `ValidationError` or `PermissionDenied`. Do not define your own copy.                                                                                                                                         |
| Exception groups      | Give a group of domain errors one base class, so a caller can catch the group.                                                                                                                                                                                              |
| Narrow catches        | Catch only what you can handle at that point. No bare or catch-all `except`. Chain the cause with `raise ... from`. Check: Ruff `E722`, `BLE001`, `S110`, `B904`.                                                                                                           |
| No comments           | Names and structure explain the code. Reasoning goes in the commit message. Silence no check. Check: `python-no-code-comments`.                                                                                                                                             |
| Flat code             | Combine conditions instead of nesting an `if` in each. Return early. Check: Ruff `SIM102`, `PLR1702`.                                                                                                                                                                       |
| Bind once             | Give each value its own name. Reassign only to accumulate inside a loop. No ternary inside a ternary. Check: `python-no-rebinding`, `python-no-nested-ternary`.                                                                                                             |
| No forwarding methods | No public method that only calls a private one with the same arguments. Check: `python-no-pass-through-wrappers`.                                                                                                                                                           |
| Config at the edge    | Read environment variables only in the settings module. Branch on a setting, not on the environment name. Check: `python-env-access-only-in-settings`, `python-no-environment-name-branching`.                                                                              |
| Domain names          | No `utils`, `helpers`, `common` or `misc` module, and no scratch file. Name a function for its domain action and a class for what it is. Check: `python-no-generic-module-names`, `python-no-scratch-modules`, `python-no-mechanism-names`.                                 |
| No retry loops        | Use tenacity, or the retries of the client. Check: `python-no-hand-rolled-retry`.                                                                                                                                                                                           |
| Log sizes             | Log the size of a collection, not its contents. Put values in fields, not in an f-string. Check: Ruff `G004` for the f-string.                                                                                                                                              |
| Real tests            | Test through a fake or a local backend, not a mock. No sleep: wait on an event or inject a clock. Assert what the code does with a setting, not the setting's value. Check: `python-tests-use-fakes`, `python-no-sleep-in-tests`, `python-tests-check-behavior-not-config`. |

## Preferences

Follow the repo when it already has a different convention. If you think the convention
is wrong, say so. Do not diverge silently.

| Rule                 | Summary                                                                                                                                                                                             |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Data models          | Pydantic `BaseModel` where untrusted data enters. `@dataclass` for a domain object with behavior. `TypedDict` for a shape with no behavior.                                                         |
| Classes for grouping | A class can hold a group of behavior and its dependencies, even with no other state.                                                                                                                |
| Composition          | Inject behavior that varies: a callable for one stateless step, a strategy object for behavior with state or several methods.                                                                       |
| Protocols over ABCs  | Inherit only for an "is a" relation that shares behavior. A shape with no shared behavior is a `Protocol`. Check: `python-prefer-protocols-over-abcs`.                                              |
| Properties           | `@property`, not `get_x()` and `set_x()`. Check: `python-properties-not-accessors`.                                                                                                                 |
| Named arguments      | Name an argument when a reader would need the signature to know its meaning. Positional is fine for `len(items)`. Check: Ruff `FBT001`, `FBT003`, for booleans only.                                |
| `match`              | `match` to branch on the value or shape of one subject. Raise on the case you do not expect.                                                                                                        |
| Comprehensions       | A comprehension for a simple map or filter. A loop for more than one condition, a nested loop, or a named middle step. Check: Ruff `PERF401`, for the simple case.                                  |
| Module jobs          | Name a module for its job in the project, not for a word from the task. Add code to the module that holds its job. Make a new module only for a new job.                                            |
| Direct imports       | Import a name from the module that defines it. No `__init__.py` that only re-exports. `__all__` only for a deliberate public API.                                                                   |
| `Literal` and `Enum` | `Literal` for a small fixed set. `Enum` when the group matters on its own: large, shared between modules, or iterated over.                                                                         |
| Strings              | Double quotes. f-strings, and `str.format()` only for a template. Check: `ruff format`; Ruff `UP031`, `UP032`.                                                                                      |
| Docstrings           | PEP 257, unless the repo sets another convention. Only for what the name and types cannot say: units, ranges, side effects, errors. No history. Check: Ruff `D`; `python-no-history-in-docstrings`. |
| Log levels           | `info` confirms the system works. `debug` helps during development. `warning` is a failure you expect. `error` is one you do not.                                                                   |

Examples: `references/patterns.md`.

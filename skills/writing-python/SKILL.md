---
name: writing-python
description: Use when you write or review Python. It covers the choices that no tool checks, such as data models, errors, classes, arguments, branching, modules and logging. The validating-python skill checks the rest.
user-invocable: false
---

# Writing Python

These rules apply on top of `writing-maintainable-code`. The `validating-python` checks
cover types, modern syntax, docstring format, comments, environment access, test fakes
and more, while you edit and when you commit. This skill covers the choices that those
checks cannot make for you.

## Data models

| Situation                                           | Use                  |
| --------------------------------------------------- | -------------------- |
| Data that enters the system: API bodies, JSON, CSV  | Pydantic `BaseModel` |
| A domain object with behavior                       | `@dataclass`         |
| A typed shape with no behavior: a return value, options | `TypedDict`      |

Pydantic validates, and validation costs time. Use it where untrusted data comes in.

## Errors

- Raise an exception that names the problem when a caller could handle the problem in
  its own way. Use a generic exception, such as `ValueError`, only for a generic case.
- Use the framework's exception when one fits, such as Django's `ValidationError` or
  `PermissionDenied`. Do not define your own copy of it.
- Give a group of domain errors one base class, so a caller can catch the group.
- Catch only what you can handle at that point.

```python
class PaymentError(Exception):
    """A payment failed."""


class InsufficientFundsError(PaymentError):
    """The account cannot cover the payment."""
```

## Classes

- Use a class to hold a group of behavior and its dependencies, even when it has no
  other state.
- Prefer composition. Inherit only for an "is a" relation, and then from an abstract
  base class.
- Inject behavior that varies. Pass a callable for one stateless step. Pass a strategy
  object for behavior that has state or more than one method.
- Do not write a public method that only calls a private method with the same
  arguments. Put the logic in the public method. Keep the pair only when a framework
  needs the public method.

Good: `Sword` is a `Weapon`, and the attack is injected.

```python
class Weapon(ABC):
    @abstractmethod
    def strike(self) -> None: ...


class Sword(Weapon):
    def __init__(self, attack: Attack) -> None:
        self._attack = attack

    def strike(self) -> None:
        self._attack.execute()
```

## Arguments

Name an argument when a reader would need the signature to know what it means. A
positional argument is fine when its meaning is clear: `len(items)`, `Path(root)`,
`users.append(user)`.

Bad:

```python
retry(fetch_data, 3, 1.5)
```

Good:

```python
retry(operation=fetch_data, max_attempts=3, delay=1.5)
```

Ruff checks only positional booleans. The rest is your call.

## Branching and loops

- Use `match` to branch on the value or the shape of one subject. Raise on the case
  that you do not expect.
- Use a comprehension for a simple map or filter. Use a loop when the logic needs more
  than one condition, a nested loop, or a name for a middle step.

## Modules

Name a module for the job that it does in the project, not for a word from the task. A
module that moves context into a replay is `context.py`, not `carry.py`. Before you add
a module, answer these questions:

1. What are the project's jobs, and which one does this code serve?
2. Does a module already hold that job? If so, add the code there. Make a new module
   only for a new job.
3. If you copy a name or a pattern from the codebase, is it a good one? Say so when it
   is not, rather than copy it.

Import a name from the module that defines it. Do not make an `__init__.py` that only
re-exports names. Define `__all__` only for a public API on purpose, such as the entry
point of a library.

## Constants and enums

Use `Literal` to limit a value to a small, fixed set. Use an `Enum` when the group of
values matters on its own: it is large, shared between modules, or iterated over.

## Docstrings

Docstrings follow PEP 257, and Ruff checks the format. Write one only when it says what
the name and the types cannot: units, valid ranges, side effects, or the errors that a
caller must handle.

## Logging

| Level                 | Use for                                                    |
| --------------------- | ---------------------------------------------------------- |
| `info`                | What confirms at a glance that the system works            |
| `debug`               | Detail that helps during development                       |
| `warning`             | A failure that you expect, such as a fallback that ran     |
| `error`, `exception`  | Something that you did not expect                          |

Log the size of a collection, not its contents.

Bad:

```python
logger.debug("got items", extra={"items": items[:3]})
```

Good:

```python
logger.debug("got items", extra={"count": len(items)})
```

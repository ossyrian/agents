# Python patterns

Examples for the rules in `SKILL.md`, in the same order.

## Semantic exceptions and exception groups

```python
class PaymentError(Exception):
    """A payment failed."""


class InsufficientFundsError(PaymentError):
    """The account cannot cover the payment."""
```

## Narrow catches

```python
def parse_config(raw: str) -> dict[str, str]:
    try:
        return json.loads(raw)
    except json.JSONDecodeError as error:
        msg = f"invalid config format: {error}"
        raise ValueError(msg) from error
```

## Flat code

```python
for item in data:
    if condition_a and condition_b and condition_c:
        do_stuff(item)
```

## Log sizes

```python
# Bad
logger.debug("got items", extra={"items": items[:3]})

# Good
logger.debug("got items", extra={"count": len(items)})
```

## Data models

| Situation                                               | Use                  |
| ------------------------------------------------------- | -------------------- |
| Data that enters the system: API bodies, JSON, CSV      | Pydantic `BaseModel` |
| A domain object with behavior                           | `@dataclass`         |
| A typed shape with no behavior: a return value, options | `TypedDict`          |

Pydantic validates, and validation costs time. Use it where untrusted data comes in.

## Composition and protocols

`Sword` gets its attack injected. `Attack` is a `Protocol`, because it describes a shape
and shares no behavior.

```python
class Attack(Protocol):
    def execute(self) -> None: ...


class Sword:
    def __init__(self, attack: Attack) -> None:
        self._attack = attack

    def strike(self) -> None:
        self._attack.execute()
```

## Named arguments

```python
# Bad
retry(fetch_data, 3, 1.5)

# Good
retry(operation=fetch_data, max_attempts=3, delay=1.5)
```

## `match`

```python
match size:
    case "one-handed":
        logger.info("swing")
    case "two-handed":
        logger.info("big swing")
    case _:
        msg = f"unknown size: {size}"
        raise ValueError(msg)
```

## Comprehensions

```python
active = [user for user in users if user.active]

result = []
for group in data:
    for item in group.items:
        if not item.active or item.type not in allowed_types:
            continue
        mode = category_map.get(item.type, "default")
        result.append(transform(item, mode=mode))
```

## Module jobs

A module that moves context into a replay is `context.py`, not `carry.py`. Before you
add a module, answer these questions:

1. What are the project's jobs, and which one does this code serve?
2. Does a module already hold that job? If so, add the code there.
3. If you copy a name or a pattern from the codebase, is it a good one? Say so when it
   is not, rather than copy it.

## Log levels

| Level                | Use for                                                |
| -------------------- | ------------------------------------------------------ |
| `info`               | What confirms at a glance that the system works        |
| `debug`              | Detail that helps during development                   |
| `warning`            | A failure that you expect, such as a fallback that ran |
| `error`, `exception` | Something that you did not expect                      |

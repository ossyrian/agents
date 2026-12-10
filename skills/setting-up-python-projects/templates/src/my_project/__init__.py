import sys


def greet(name: str) -> str:
    return f"Hello, {name}!"


def main() -> None:
    sys.stdout.write(f"{greet('world')}\n")

from importlib.metadata import entry_points

import pytest

from my_project import greet


def test_the_console_script_prints_the_greeting(
    capsys: pytest.CaptureFixture[str],
) -> None:
    (script,) = entry_points(group="console_scripts", name="my-project")
    script.load()()
    assert capsys.readouterr().out == "Hello, world!\n"


@pytest.mark.parametrize(
    ("name", "expected"),
    [
        pytest.param("Ada", "Hello, Ada!", id="a name"),
        pytest.param("", "Hello, !", id="an empty name"),
    ],
)
def test_greet(name: str, expected: str) -> None:
    assert greet(name) == expected

import sys


def test_runs_in_project_venv() -> None:
    assert ".venv" in sys.prefix

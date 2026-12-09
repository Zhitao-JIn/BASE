import sys


def test_runs_in_project_venv():
    assert ".venv" in sys.prefix

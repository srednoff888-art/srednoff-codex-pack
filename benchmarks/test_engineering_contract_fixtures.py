"""Expose installed synthetic fixtures to the benchmark test suite."""

from pathlib import Path
from runpy import run_path

_fixture = run_path(str(Path(__file__).resolve().parents[1] / "evals" / "principal_contracts.py"))
ContractFixtureTest = _fixture["ContractFixtureTest"]
DrainRaceTest = _fixture["DrainRaceTest"]

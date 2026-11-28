
import pytest
import runpy
from pathlib import Path

# Path to the main Python program
SCRIPT_PATH = (
    Path(__file__).resolve().parent.parent
    / "src"
    / "paySlip"
    / "PaySlip.py"
)


def run_program(monkeypatch, capsys, inputs):
    # Provide input values
    input_values = iter(inputs)
    monkeypatch.setattr(
        "builtins.input",
        lambda _: next(input_values)
    )

    # Execute the payroll program
    runpy.run_path(str(SCRIPT_PATH))

    # Capture output
    return capsys.readouterr().out


def test_payroll_calculation(monkeypatch, capsys):
    output = run_program(
        monkeypatch,
        capsys,
        ["Asha", "50000", "40", "12"]
    )

    assert "Employee : Asha" in output
    assert "Gross : 70000.00" in output
    assert "PF : 6000.00" in output
    assert "Net pay : 64000.00" in output


def test_zero_percent_hra(monkeypatch, capsys):
    output = run_program(
        monkeypatch,
        capsys,
        ["Rahul", "30000", "0", "10"]
    )

    assert "Gross : 30000.00" in output
    assert "PF : 3000.00" in output
    assert "Net pay : 27000.00" in output


def test_zero_percent_pf(monkeypatch, capsys):
    output = run_program(
        monkeypatch,
        capsys,
        ["Priya", "40000", "25", "0"]
    )

    assert "Gross : 50000.00" in output
    assert "PF : 0.00" in output
    assert "Net pay : 50000.00" in output

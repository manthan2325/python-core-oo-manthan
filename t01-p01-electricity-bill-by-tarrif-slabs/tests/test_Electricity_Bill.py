
import pytest
import runpy
from pathlib import Path

# Locate the main Python program
SCRIPT_PATH = (
    Path(__file__).resolve().parent.parent
    / "src"
    / "electricity_bill"
    / "Electricity_Bill.py"
)


def run_program(monkeypatch, capsys, units):
    # Provide input to the program
    monkeypatch.setattr("builtins.input", lambda _: str(units))

    # Execute the main Python file
    runpy.run_path(str(SCRIPT_PATH))

    # Capture program output
    return capsys.readouterr().out


def test_free_units(monkeypatch, capsys):
    output = run_program(monkeypatch, capsys, 50)

    assert "Energy charge: 0.00" in output
    assert "Fixed charge: 50.00" in output
    assert "Total payable: 50.00" in output


def test_100_units(monkeypatch, capsys):
    output = run_program(monkeypatch, capsys, 100)

    assert "Energy charge: 0.00" in output
    assert "Total payable: 50.00" in output


def test_150_units(monkeypatch, capsys):
    output = run_program(monkeypatch, capsys, 150)

    assert "Energy charge: 125.00" in output
    assert "Total payable: 175.00" in output


def test_200_units(monkeypatch, capsys):
    output = run_program(monkeypatch, capsys, 200)

    assert "Energy charge: 250.00" in output
    assert "Total payable: 300.00" in output


def test_above_200_units(monkeypatch, capsys):
    output = run_program(monkeypatch, capsys, 250)

    assert "Energy charge: 450.00" in output
    assert "Total payable: 500.00" in output


def test_negative_units(monkeypatch, capsys):
    output = run_program(monkeypatch, capsys, -10)

    assert "Invalid input!" in output
    assert "Total payable:" not in output

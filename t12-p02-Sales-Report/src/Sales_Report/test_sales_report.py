from pathlib import Path

import pytest

from sales_report import Sale, write_summary


@pytest.fixture
def sales_data() -> list[Sale]:
    return [
        {"region": "South", "amount": 100},
        {"region": "North", "amount": 150},
        {"region": "North", "amount": 100},
    ]


def test_summary_groups_and_sorts_regions(
    sales_data: list[Sale], tmp_path: Path
) -> None:
    path = tmp_path / "summary.csv"
    write_summary(sales_data, path)
    assert path.read_text(encoding="utf-8").splitlines() == [
        "region,total",
        "North,250",
        "South,100",
    ]


def test_empty_summary_has_header(tmp_path: Path) -> None:
    path = tmp_path / "summary.csv"
    write_summary([], path)
    assert path.read_text(encoding="utf-8").splitlines() == ["region,total"]

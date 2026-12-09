
"""
Problem: Test Report Exporters
Author: Manthan Hanchate
"""

import pytest

from exporters import (
    Exporter,
    get_exporter,
    UnsupportedFormatError
)


rows = [
    {"id": 1, "name": "Asha"},
    {"id": 2, "name": "Ravi"}
]


def test_csv_exporter():
    exporter = get_exporter("csv")

    assert exporter.export(rows) == (
        "id,name\n1,Asha\n2,Ravi"
    )


def test_json_exporter():
    exporter = get_exporter("json")

    assert exporter.export(rows) == (
        '[{"id": 1, "name": "Asha"}, '
        '{"id": 2, "name": "Ravi"}]'
    )


def test_html_exporter():
    exporter = get_exporter("html")

    assert exporter.export(rows) == (
        "<table>"
        "<tr><td>1</td><td>Asha</td></tr>"
        "<tr><td>2</td><td>Ravi</td></tr>"
        "</table>"
    )


def test_unsupported_format():
    with pytest.raises(UnsupportedFormatError):
        get_exporter("pdf")


def test_abstract_class():
    with pytest.raises(TypeError):
        Exporter()

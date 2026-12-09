
"""
Problem: Report Exporters Using ABC and Factory
Author: Manthan Hanchate
"""

from abc import ABC, abstractmethod
import json


class UnsupportedFormatError(Exception):
    pass


class Exporter(ABC):

    @abstractmethod
    def export(self, rows):
        pass


class CsvExporter(Exporter):

    def export(self, rows):
        result = "id,name\n"

        for row in rows:
            result += f"{row['id']},{row['name']}\n"

        return result.strip()


class JsonExporter(Exporter):

    def export(self, rows):
        return json.dumps(rows)


class HtmlExporter(Exporter):

    def export(self, rows):
        result = "<table>"

        for row in rows:
            result += f"<tr><td>{row['id']}</td>"
            result += f"<td>{row['name']}</td></tr>"

        result += "</table>"

        return result


def get_exporter(extension):

    if extension == "csv":
        return CsvExporter()

    elif extension == "json":
        return JsonExporter()

    elif extension == "html":
        return HtmlExporter()

    else:
        raise UnsupportedFormatError(
            f"'{extension}' is not supported. Use: csv, json, html"
        )

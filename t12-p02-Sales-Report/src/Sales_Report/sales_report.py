"""Write a regional sales summary in alphabetical order."""

import csv
from collections import defaultdict
from collections.abc import Iterable
from pathlib import Path
from typing import TypedDict


class Sale(TypedDict):
    region: str
    amount: int


def write_summary(sales: Iterable[Sale], path: Path) -> None:
    totals: defaultdict[str, int] = defaultdict(int)
    for sale in sales:
        totals[sale["region"]] += sale["amount"]

    with path.open("w", encoding="utf-8", newline="") as report:
        writer = csv.writer(report)
        writer.writerow(("region", "total"))
        writer.writerows(sorted(totals.items()))

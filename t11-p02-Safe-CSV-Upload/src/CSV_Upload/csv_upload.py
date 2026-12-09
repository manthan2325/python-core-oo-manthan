"""Process valid payment rows and report errors by line number."""

import csv
from pathlib import Path
from tempfile import TemporaryDirectory
from typing import TypedDict


class InvalidAmountError(ValueError):
    pass


class UploadResult(TypedDict):
    processed: int
    failed: list[tuple[int, str]]
    total: int


def parse_amount(value: str) -> int:
    try:
        return int(value)
    except ValueError as error:
        raise InvalidAmountError(f"invalid amount: {value}") from error


def process_upload(path: Path) -> UploadResult:
    lock_path = path.with_name(f"{path.name}.lock")
    lock_path.touch(exist_ok=False)
    result: UploadResult = {"processed": 0, "failed": [], "total": 0}
    try:
        with path.open(encoding="utf-8", newline="") as upload:
            rows = csv.reader(upload)
            if next(rows, None) != ["id", "amount"]:
                raise ValueError("expected CSV header: id,amount")

            while True:
                line_number = rows.line_num + 1
                row = next(rows, None)
                if row is None:
                    break
                if len(row) != 2 or not row[0].strip():
                    result["failed"].append((line_number, "expected id and amount"))
                    continue
                try:
                    amount = parse_amount(row[1])
                except InvalidAmountError as error:
                    result["failed"].append((line_number, str(error)))
                else:
                    result["processed"] += 1
                    result["total"] += amount
    finally:
        lock_path.unlink(missing_ok=True)
    return result


if __name__ == "__main__":
    with TemporaryDirectory() as directory:
        path = Path(directory) / "payments.csv"
        path.write_text("id,amount\n1,100\n2,abc\n3,300\n", encoding="utf-8")
        print(process_upload(path))

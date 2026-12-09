"""Collect customer validation failures for grouped reporting."""

from collections.abc import Iterable, Mapping


def import_customers(records: Iterable[Mapping[str, object]]) -> list[int]:
    imported_ids: list[int] = []
    errors: list[ValueError | KeyError] = []
    for record in records:
        try:
            customer_id = record["id"]
            if type(customer_id) is not int:
                raise ValueError("id must be int")
            if "age" not in record:
                raise KeyError(f"id {customer_id}: missing age")

            age = record["age"]
            if type(age) is not int:
                raise ValueError(f"id {customer_id}: age must be int")
            if age < 0:
                raise ValueError(f"id {customer_id}: age must be >= 0")
        except (ValueError, KeyError) as error:
            errors.append(error)
        else:
            imported_ids.append(customer_id)

    print(f"imported ids: {imported_ids}")
    if errors:
        raise ExceptionGroup("customer import errors", errors)
    return imported_ids


if __name__ == "__main__":
    records: list[dict[str, object]] = [
        {"id": 1, "age": 30},
        {"id": 2, "age": -5},
        {"id": 3},
        {"id": 4, "age": "x"},
    ]
    try:
        import_customers(records)
    except* ValueError as group:
        print(f"ValueError group: {[str(error) for error in group.exceptions]}")
    except* KeyError as group:
        print(f"KeyError group: {[error.args[0] for error in group.exceptions]}")

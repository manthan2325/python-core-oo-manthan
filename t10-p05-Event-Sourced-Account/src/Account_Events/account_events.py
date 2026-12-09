"""Serialize immutable account events and replay a single account's history."""

from collections.abc import Iterable, Mapping
from dataclasses import asdict, dataclass
from typing import TypedDict, cast


class UnknownEventError(ValueError):
    pass


@dataclass(frozen=True, slots=True, kw_only=True)
class Deposited:
    account_id: str
    amount: int


@dataclass(frozen=True, slots=True, kw_only=True)
class Withdrawn:
    account_id: str
    amount: int


type_registry: dict[str, type[Deposited] | type[Withdrawn]] = {
    cls.__name__: cls for cls in (Deposited, Withdrawn)
}


class EventData(TypedDict):
    type: str
    account_id: str
    amount: int


def to_dict(event: Deposited | Withdrawn) -> EventData:
    return cast(EventData, {"type": type(event).__name__, **asdict(event)})


def from_dict(data: Mapping[str, object]) -> Deposited | Withdrawn:
    event_type = data.get("type")
    if not isinstance(event_type, str) or event_type not in type_registry:
        raise UnknownEventError(f"unknown event type: {event_type!r}")
    account_id, amount = data["account_id"], data["amount"]
    if not isinstance(account_id, str) or type(amount) is not int:
        raise ValueError("account_id must be a string and amount must be an integer")
    return type_registry[event_type](account_id=account_id, amount=amount)


def replay(events: Iterable[Deposited | Withdrawn]) -> int:
    account_id = None
    balance = 0
    for event in events:
        if account_id is None:
            account_id = event.account_id
        elif event.account_id != account_id:
            raise ValueError("all events must belong to the same account")
        if isinstance(event, Deposited):
            balance += event.amount
        else:
            balance -= event.amount
    return balance


if __name__ == "__main__":
    history: list[Deposited | Withdrawn] = [
        Deposited(account_id="A1", amount=500),
        Withdrawn(account_id="A1", amount=200),
    ]
    print(replay(history))
    print([to_dict(event) for event in history])

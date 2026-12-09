"""Run fulfillment steps and roll back completed work in reverse order."""

from collections.abc import Callable, Iterable
from dataclasses import dataclass


@dataclass
class Step:
    name: str
    action: Callable[[], None]
    compensation_name: str
    compensate: Callable[[], None]


def run_saga(steps: Iterable[Step]) -> list[str]:
    log: list[str] = []
    completed: list[Step] = []
    for step in steps:
        try:
            step.action()
        except Exception:
            log.append(f"{step.name}:FAILED")
            break
        log.append(f"{step.name}:ok")
        completed.append(step)
    else:
        return log

    for step in reversed(completed):
        try:
            step.compensate()
        except Exception:
            log.append(f"{step.compensation_name}:FAILED")
        else:
            log.append(f"{step.compensation_name}:ok")
    return log


if __name__ == "__main__":

    def ok() -> None:
        pass

    def fail() -> None:
        raise RuntimeError("Shipment creation failed")

    steps = [
        Step("reserve_stock", ok, "release_stock", ok),
        Step("charge_card", ok, "refund", ok),
        Step("create_shipment", fail, "cancel_shipment", ok),
    ]
    print(run_saga(steps))

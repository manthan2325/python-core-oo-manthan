"""Order totals and validation for individual line items."""

from dataclasses import dataclass


@dataclass
class LineItem:
    sku: str
    qty: int
    unit_price: float

    def __post_init__(self) -> None:
        if self.qty <= 0:
            raise ValueError(f"qty must be positive for sku {self.sku}")
        if not self.unit_price >= 0:
            raise ValueError(f"unit_price must be nonnegative for sku {self.sku}")


@dataclass
class Order:
    order_id: str
    items: list[LineItem]

    @property
    def total(self) -> float:
        return sum((item.qty * item.unit_price for item in self.items), 0.0)


if __name__ == "__main__":
    print(Order("O1", [LineItem("P1", 2, 499.0), LineItem("P2", 1, 150.0)]).total)
    try:
        Order("O2", [LineItem("P2", 0, 150.0)])
    except ValueError as error:
        print(f"{type(error).__name__}: {error}")

"""Process payments through an injected gateway with bounded retries."""

from typing import Literal, Protocol


class GatewayTimeout(TimeoutError):
    pass


class PaymentGateway(Protocol):
    def charge(self, amount: int, token: str) -> dict[str, str]: ...


class PaymentService:
    def __init__(self, gateway: PaymentGateway) -> None:
        self.gateway = gateway

    def pay(self, amount: int, token: str) -> Literal["PAID", "FAILED"]:
        for _ in range(3):
            try:
                response = self.gateway.charge(amount, token)
            except GatewayTimeout:
                continue
            return "PAID" if response.get("status") == "ok" else "FAILED"
        return "FAILED"

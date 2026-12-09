import socket
from unittest.mock import Mock, call

import pytest

from payment_service import GatewayTimeout, PaymentService


@pytest.fixture(autouse=True)
def block_sockets(monkeypatch: pytest.MonkeyPatch) -> None:
    def deny_connection(*args: object, **kwargs: object) -> None:
        raise AssertionError("Network access is disabled for payment tests")

    monkeypatch.setattr(socket, "socket", deny_connection)
    monkeypatch.setattr(socket, "create_connection", deny_connection)


@pytest.fixture
def gateway() -> Mock:
    return Mock(spec=["charge"])


def test_success_charges_once(gateway: Mock) -> None:
    gateway.charge.return_value = {"status": "ok"}

    assert PaymentService(gateway).pay(500, "tok_123") == "PAID"
    gateway.charge.assert_called_once_with(500, "tok_123")


def test_repeated_timeouts_stop_after_three_attempts(gateway: Mock) -> None:
    gateway.charge.side_effect = GatewayTimeout

    assert PaymentService(gateway).pay(500, "tok_123") == "FAILED"
    assert gateway.charge.call_args_list == [call(500, "tok_123")] * 3


@pytest.mark.parametrize("timeout_count", [1, 2])
def test_payment_recovers_after_timeout(gateway: Mock, timeout_count: int) -> None:
    gateway.charge.side_effect = [GatewayTimeout()] * timeout_count + [{"status": "ok"}]

    assert PaymentService(gateway).pay(500, "tok_123") == "PAID"
    assert gateway.charge.call_args_list == [call(500, "tok_123")] * (timeout_count + 1)


def test_decline_is_not_retried(gateway: Mock) -> None:
    gateway.charge.return_value = {"status": "declined"}

    assert PaymentService(gateway).pay(500, "tok_123") == "FAILED"
    gateway.charge.assert_called_once_with(500, "tok_123")


def test_unexpected_gateway_error_propagates(gateway: Mock) -> None:
    gateway.charge.side_effect = ValueError("invalid token")

    with pytest.raises(ValueError, match="invalid token"):
        PaymentService(gateway).pay(500, "tok_123")

    gateway.charge.assert_called_once_with(500, "tok_123")

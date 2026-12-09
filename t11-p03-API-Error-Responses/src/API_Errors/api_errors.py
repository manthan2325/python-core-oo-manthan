"""Translate application exceptions into consistent public responses."""

import logging
from collections.abc import Callable

logger = logging.getLogger(__name__)


class AppError(Exception):
    status = 500
    code = "INTERNAL"


class UserNotFound(AppError):
    status = 404
    code = "USER_NOT_FOUND"

    def __init__(self, user_id: int) -> None:
        super().__init__(f"User {user_id} not found")


class ServiceUnavailable(AppError):
    status = 503
    code = "SERVICE_UNAVAILABLE"

    def __init__(self, service: str) -> None:
        super().__init__(f"{service} is unavailable")


def to_response(exc: Exception) -> tuple[int, dict[str, dict[str, str]]]:
    if exc.__cause__ is not None:
        logger.error("Application error cause", exc_info=exc.__cause__)

    if isinstance(exc, (UserNotFound, ServiceUnavailable)):
        return exc.status, {"error": {"code": exc.code, "message": str(exc)}}
    return 500, {"error": {"code": "INTERNAL", "message": "Internal server error"}}


def call_service(service: str, operation: Callable[[], None]) -> None:
    try:
        operation()
    except TimeoutError as exc:
        raise ServiceUnavailable(service) from exc


if __name__ == "__main__":

    def timeout() -> None:
        raise TimeoutError("Order service connection timed out")

    print(to_response(UserNotFound(42)))
    try:
        call_service("orders", timeout)
    except ServiceUnavailable as error:
        print(to_response(error))
    print(to_response(ValueError("db password is x")))

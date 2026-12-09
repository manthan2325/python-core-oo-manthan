import pytest

from coupon import InvalidCouponError, apply_coupon


@pytest.mark.parametrize(
    ("total", "code", "expected"),
    [(1000, "SAVE10", 900.0), (1000, "FLAT200", 800.0), (150, "FLAT200", 0.0)],
)
def test_apply_coupon(total: float, code: str, expected: float) -> None:
    assert apply_coupon(total, code) == pytest.approx(expected)


def test_invalid_coupon() -> None:
    with pytest.raises(InvalidCouponError, match="BAD"):
        apply_coupon(1000, "BAD")

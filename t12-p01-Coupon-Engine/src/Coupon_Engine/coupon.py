"""Apply percentage and fixed-value coupon discounts."""


class InvalidCouponError(ValueError):
    pass


def apply_coupon(total: float, code: str) -> float:
    if code == "SAVE10":
        return total * 0.9
    if code == "FLAT200":
        return max(0.0, total - 200.0)
    raise InvalidCouponError(f"invalid coupon code: {code}")

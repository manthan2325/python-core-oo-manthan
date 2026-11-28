
import pytest
from decimal import Decimal
import sys
from pathlib import Path

# Add src folder to Python path
sys.path.insert(
    0,
    str(Path(__file__).resolve().parent.parent 
        / "src"
        / "Normalize_Vendor"
    )
)

from normalize_vendor import normalize_price


# Test integer input
def test_integer_price():
    assert normalize_price(499) == Decimal("499.00")


# Test float input
def test_float_price():
    assert normalize_price(499.5) == Decimal("499.50")


# Test string input
def test_string_price():
    assert normalize_price("499.50") == Decimal("499.50")


# Test comma-separated price
def test_comma_price():
    assert normalize_price("1,299.00") == Decimal("1299.00")


# Test spaces in price
def test_spaces_price():
    assert normalize_price(" 79 ") == Decimal("79.00")


# Test None input
def test_none_price():
    assert normalize_price(None) is None


# Test invalid list input
def test_invalid_list():
    with pytest.raises(TypeError):
        normalize_price([499])


# Test invalid boolean input
def test_invalid_boolean():
    with pytest.raises(TypeError):
        normalize_price(True)


# Test invalid dictionary input
def test_invalid_dictionary():
    with pytest.raises(TypeError):
        normalize_price({"price": 499})


# Test invalid string format
def test_invalid_string():
    with pytest.raises(ValueError):
        normalize_price("hello")

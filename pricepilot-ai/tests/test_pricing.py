from decimal import Decimal
from app.pricing import percentage_change, classify_change

def test_percentage_change():
    assert percentage_change(Decimal("100"), Decimal("90")) == Decimal("-10.0")

def test_decrease():
    assert classify_change(Decimal("100"), Decimal("95")) == "price_decrease"

def test_small_change_ignored():
    assert classify_change(Decimal("100"), Decimal("99.5")) is None

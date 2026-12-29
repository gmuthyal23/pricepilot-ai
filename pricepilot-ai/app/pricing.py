from decimal import Decimal

def percentage_change(old: Decimal, new: Decimal):
    if old is None or old == 0:
        return None
    return ((new - old) / old) * Decimal("100")

def classify_change(old: Decimal, new: Decimal, threshold_pct=Decimal("1")):
    change = percentage_change(old, new)
    if change is None or abs(change) < threshold_pct:
        return None
    return "price_decrease" if change < 0 else "price_increase"

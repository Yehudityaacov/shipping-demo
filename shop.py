def shipping_fee(amount: float) -> float:
    """Calculate the shipping fee in dollars."""
    if amount > 50:
     return 0.0
    return 5.0
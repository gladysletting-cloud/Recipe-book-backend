def scale_quantity(quantity: float | None, base: int, target: int) -> float | None:
    if quantity is None:
        return None
    return round(quantity * target / base, 2)

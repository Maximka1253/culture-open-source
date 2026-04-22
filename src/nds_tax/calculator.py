"""Simple NDS calculator for purchases with fixed 22% rate."""

NDS_RATE_PERCENT = 22


class NDSResult:
    def __init__(self, base_price, nds_amount, total_price, rate_percent=NDS_RATE_PERCENT):
        self.base_price = base_price
        self.nds_amount = nds_amount
        self.total_price = total_price
        self.rate_percent = rate_percent

    def __repr__(self):
        return (
            f"NDSResult(base_price={self.base_price}, nds_amount={self.nds_amount}, "
            f"total_price={self.total_price}, rate_percent={self.rate_percent})"
        )


def calculate_nds(price_without_nds):
    """Calculate NDS (22%) and final purchase price."""
    base = _to_float(price_without_nds)

    if base < 0:
        raise ValueError("price_without_nds must be >= 0")

    base = _round_money(base)
    nds = _round_money(base * NDS_RATE_PERCENT / 100)
    total = _round_money(base + nds)

    return NDSResult(
        base_price=base,
        nds_amount=nds,
        total_price=total,
    )


def add_nds(price_without_nds):
    """Return only final price with NDS (22%)."""
    return calculate_nds(price_without_nds).total_price


def _to_float(value):
    return float(value)


def _round_money(value):
    return round(value + 1e-12, 2)

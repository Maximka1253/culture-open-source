import pytest

from nds_tax import NDS_RATE_PERCENT, add_nds, calculate_nds


def test_calculate_nds_basic_case():
    result = calculate_nds(1000)

    assert result.base_price == 1000.0
    assert result.nds_amount == 220.0
    assert result.total_price == 1220.0
    assert result.rate_percent == NDS_RATE_PERCENT


def test_add_nds_returns_total_only():
    assert add_nds(500) == 610.0


def test_negative_price_raises_error():
    with pytest.raises(ValueError):
        calculate_nds(-1)

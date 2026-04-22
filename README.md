# nds_tax

Простейший Python-пакет для расчета НДС 22% при покупке.

## Установка

```bash
python3 -m pip install --index-url https://test.pypi.org/simple/ --extra-index-url https://pypi.org/simple/ nds-tax
```

## Использование

```python
from nds_tax import calculate_nds, add_nds

result = calculate_nds(1000)
print(result.base_price)   # 1000.00
print(result.nds_amount)   # 220.00
print(result.total_price)  # 1220.00
print(result.rate_percent) # 22

print(add_nds(500))        # 610.00
```

## API

- `calculate_nds(price_without_nds)` -> `NDSResult`
- `add_nds(price_without_nds)` -> `float`
- `NDS_RATE_PERCENT` -> `22`

## Ограничения

- Поддерживается только одна ставка НДС: **22%**.
- При отрицательной цене выбрасывается `ValueError`.

from decimal import Decimal, ROUND_HALF_UP

def invoice_total(quantity, unit_price, discount_pct, tax_pct):
    """Return the invoice total after discount and tax."""
    quantity = Decimal (str(quantity))
    unit_price = Decimal (str(unit_price))
    discount_pct = Decimal (str(discount_pct))
    tax_pct = Decimal(str(tax_pct))
  
    if quantity < 0 or unit_price < 0 or tax_pct < 0:
        raise ValueError("quantity, price and tax must not be negative")
    if not 0 <= discount_pct <= 100:
        raise ValueError("discount must be between 0 and 100")

    discounted = quantity * unit_price * (1 - discount_pct / 100 )
    total = discounted * (1 + tax_pct / 100)
    return total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP)

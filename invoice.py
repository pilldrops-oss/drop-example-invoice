"""Small invoice helpers: line totals, discounts and tax."""

from decimal import ROUND_HALF_UP, Decimal


def line_total(unit_price, quantity):
    return unit_price * quantity


def subtotal(lines):
    return sum(line_total(price, qty) for price, qty in lines)


def apply_discount(amount, percent):
    if not 0 <= percent <= 100:
        raise ValueError("discount must be between 0 and 100")
    return amount * (100 - percent) / 100


def invoice_total(lines, discount_percent=0, tax_percent=0):
    # Work in Decimal so binary floats such as 2.675 (stored as 2.67499...)
    # keep their decimal value, then round half up to the cent as invoices do.
    discounted = Decimal(str(apply_discount(subtotal(lines), discount_percent)))
    total = discounted * (100 + tax_percent) / 100
    return float(total.quantize(Decimal("0.01"), rounding=ROUND_HALF_UP))


def format_money(amount, currency="USD"):
    return f"{amount:,.2f} {currency}"

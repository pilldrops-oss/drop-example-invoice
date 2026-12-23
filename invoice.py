"""Small invoice helpers: line totals, discounts and tax."""


def line_total(unit_price, quantity):
    return unit_price * quantity


def subtotal(lines):
    return sum(line_total(price, qty) for price, qty in lines)


def apply_discount(amount, percent):
    if not 0 <= percent <= 100:
        raise ValueError("discount must be between 0 and 100")
    return amount * (100 - percent) / 100


def invoice_total(lines, discount_percent=0, tax_percent=0):
    discounted = apply_discount(subtotal(lines), discount_percent)
    return round(discounted * (100 + tax_percent) / 100, 2)


def format_money(amount, currency="USD"):
    return f"{amount:,.2f} {currency}"

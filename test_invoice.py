import unittest

from invoice import apply_discount, format_money, invoice_total, subtotal


class InvoiceTest(unittest.TestCase):
    def test_subtotal(self):
        self.assertEqual(subtotal([(10, 2), (5, 1)]), 25)

    def test_discount_out_of_range(self):
        with self.assertRaises(ValueError):
            apply_discount(100, 120)

    def test_total_with_discount_and_tax(self):
        self.assertEqual(invoice_total([(100, 1)], discount_percent=10, tax_percent=20), 108.0)

    def test_total_rounds_half_cents_up(self):
        # 2.675 is a half cent: invoices round it up to 2.68.
        self.assertEqual(invoice_total([(2.675, 1)]), 2.68)

    def test_format_money(self):
        self.assertEqual(format_money(1234.5), "1,234.50 USD")


if __name__ == "__main__":
    unittest.main()

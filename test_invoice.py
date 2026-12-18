import unittest
from invoice import invoice_total

class InvoiceTest(unittest.TestCase):
    def test_discount_before_tax(self):
         self.assertEqual(str(invoice_total(2, 50, 10, 20)), "108.00")
    def test_full_discount(self):
         self.assertEqual(str(invoice_total(1, 80, 100, 20)), "0.00")
    def test_reject_bad_discount(self):
         with self.assertRaises(ValueError):
             invoice_total(1, 80, 101, 20)

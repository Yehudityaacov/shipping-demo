import unittest
from shop import shipping_fee
class TestShippingFee(unittest.TestCase):
    def test_standard_shipping(self):
        self.assertEqual(shipping_fee(30), 5.0)
    def test_free_shipping(self):
        self.assertEqual(shipping_fee(70), 0.0)
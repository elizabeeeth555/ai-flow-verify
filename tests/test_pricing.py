import unittest

from src.pricing import price_with_discount, price_with_tax


class PriceWithTaxTest(unittest.TestCase):
    def test_default_rate_is_10_percent(self):
        self.assertEqual(price_with_tax(100), 110)

    def test_ac2_price_200_default_rate(self):
        self.assertEqual(price_with_tax(200), 220)

    def test_fraction_is_truncated(self):
        self.assertEqual(price_with_tax(99), 108)  # 108.9
        self.assertEqual(price_with_tax(1, 8), 1)  # 1.08

    def test_custom_rate_and_zero(self):
        self.assertEqual(price_with_tax(200, 8), 216)
        self.assertEqual(price_with_tax(0), 0)
        self.assertEqual(price_with_tax(100, 0), 100)

    def test_invalid_input_raises(self):
        for args in [(-1,), (100, -1), (1.5,), (100, 8.0), (True,), ("100",)]:
            with self.subTest(args=args):
                with self.assertRaises(ValueError):
                    price_with_tax(*args)

    def test_invalid_rate_type_raises(self):
        for rate in [True, False, "10", "abc", None]:
            with self.subTest(rate=rate):
                with self.assertRaises(ValueError):
                    price_with_tax(100, rate)


class PriceWithDiscountTest(unittest.TestCase):
    def test_ac1_basic(self):
        self.assertEqual(price_with_discount(1000, 10), 900)

    def test_ac2_truncated(self):
        self.assertEqual(price_with_discount(999, 10), 899)

    def test_ac3_zero_discount(self):
        self.assertEqual(price_with_discount(1000, 0), 1000)

    def test_ac4_full_discount(self):
        self.assertEqual(price_with_discount(1000, 100), 0)

    def test_ac5_invalid_rate(self):
        for rate in [101, -1, 10.5, 10.0, "10", True, False]:
            with self.subTest(rate=rate):
                with self.assertRaises(ValueError):
                    price_with_discount(1000, rate)

    def test_ac6_invalid_price(self):
        for price in [-1, 1.5, 100.0, "1000", True, False]:
            with self.subTest(price=price):
                with self.assertRaises(ValueError):
                    price_with_discount(price, 10)

    def test_price_zero(self):
        self.assertEqual(price_with_discount(0, 50), 0)


if __name__ == "__main__":
    unittest.main()

import unittest
from fare import fare_cents


class FareTests(unittest.TestCase):
    def test_first_zone(self):
        self.assertEqual(fare_cents(1), 200)

    def test_additional_zones(self):
        self.assertEqual(fare_cents(3), 300)

    def test_invalid_trip(self):
        with self.assertRaises(ValueError):
            fare_cents(0)

    def test_negative_zone_count_is_rejected(self):
        # Without the guard, the formula would quietly discount the fare:
        # -1 zones -> 100 cents, -3 zones -> 0 cents, -5 zones -> -100 cents.
        for zones in (-1, -3, -5):
            with self.subTest(zones=zones):
                with self.assertRaisesRegex(ValueError, "zones must be positive"):
                    fare_cents(zones)

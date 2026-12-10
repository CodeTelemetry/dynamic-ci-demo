import unittest
from fare import fare_cents


class FareTests(unittest.TestCase):
    def test_first_zone(self):
        self.assertEqual(fare_cents(1), 200)

    def test_two_zones(self):
        self.assertEqual(fare_cents(2), 275)

    def test_additional_zones(self):
        self.assertEqual(fare_cents(3), 350)

    def test_invalid_trip(self):
        with self.assertRaises(ValueError) as caught:
            fare_cents(0)
        self.assertEqual(str(caught.exception), "zones must be positive (received 0)")

import unittest

from split_bill.core import format_euros, parse_amount, split


class ParseAmountTest(unittest.TestCase):
    def test_comma_decimal(self):
        self.assertEqual(parse_amount("12,50"), 1250)

    def test_dot_decimal(self):
        self.assertEqual(parse_amount("12.5"), 1250)

    def test_integer(self):
        self.assertEqual(parse_amount("60"), 6000)

    def test_invalid_text(self):
        with self.assertRaises(ValueError):
            parse_amount("abc")

    def test_negative(self):
        with self.assertRaises(ValueError):
            parse_amount("-5")

    def test_too_many_decimals(self):
        with self.assertRaises(ValueError):
            parse_amount("1,234")


class SplitTest(unittest.TestCase):
    def test_even_split(self):
        self.assertEqual(
            split(6000, ["Ana", "Luis", "Marta"]),
            {"Ana": 2000, "Luis": 2000, "Marta": 2000},
        )

    def test_uneven_split_gives_extra_cent_to_first_on_tie(self):
        self.assertEqual(
            split(1000, ["Ana", "Luis", "Marta"]),
            {"Ana": 334, "Luis": 333, "Marta": 333},
        )

    def test_shares_add_up_to_total_when_not_divisible(self):
        shares = split(1000, ["Ana", "Luis", "Marta"])
        self.assertEqual(sum(shares.values()), 1000)

    def test_no_people(self):
        with self.assertRaises(ValueError):
            split(1000, [])


class FormatEurosTest(unittest.TestCase):
    def test_format(self):
        self.assertEqual(format_euros(1250), "12,50 €")

    def test_small_amount(self):
        self.assertEqual(format_euros(5), "0,05 €")


if __name__ == "__main__":
    unittest.main()

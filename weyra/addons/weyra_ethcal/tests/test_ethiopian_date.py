from datetime import date, timedelta

from odoo.tests import TransactionCase, tagged

from ..utils import ethiopian_date as eth


@tagged("weyra")
class TestEthiopianDate(TransactionCase):
    def test_known_conversions(self):
        cases = {
            date(2026, 12, 16): (2019, 4, 7),  # Tahsas 7, 2019
            date(2026, 9, 11): (2019, 1, 1),  # New Year 2019
            date(2023, 9, 12): (2016, 1, 1),  # New Year after a leap year
            date(2023, 9, 11): (2015, 13, 6),  # Pagume 6 (leap year 2015)
            date(2024, 9, 10): (2016, 13, 5),  # Pagume 5 (normal year)
            date(2026, 1, 7): (2018, 4, 29),  # Genna (Ethiopian Christmas)
        }
        for greg, expected in cases.items():
            with self.subTest(greg=greg):
                self.assertEqual(eth.to_ethiopian(greg), expected)
                self.assertEqual(eth.to_gregorian(*expected), greg)

    def test_new_year_dates(self):
        self.assertEqual(eth.new_year(2017), date(2024, 9, 11))
        self.assertEqual(eth.new_year(2018), date(2025, 9, 11))
        self.assertEqual(eth.new_year(2019), date(2026, 9, 11))
        self.assertEqual(eth.new_year(2020), date(2027, 9, 12))

    def test_round_trip_every_day(self):
        day = date(1990, 1, 1)
        end = date(2060, 12, 31)
        while day <= end:
            year, month, d = eth.to_ethiopian(day)
            self.assertEqual(eth.to_gregorian(year, month, d), day)
            day += timedelta(days=1)

    def test_invalid_dates(self):
        with self.assertRaises(ValueError):
            eth.to_gregorian(2018, 13, 6)  # 2018 is not a leap year
        with self.assertRaises(ValueError):
            eth.to_gregorian(2019, 14, 1)
        with self.assertRaises(ValueError):
            eth.to_gregorian(2019, 2, 31)
        self.assertEqual(eth.days_in_month(2019, 13), 6)

    def test_formatting_and_mixin(self):
        self.assertEqual(eth.format_ethiopian(date(2026, 12, 16), "en"), "Tahsas 7, 2019")
        self.assertIn("ታኅሣሥ", eth.format_ethiopian(date(2026, 12, 16), "am"))
        self.assertEqual(eth.format_ethiopian(None), "")
        mixin = self.env["weyra.eth.mixin"]
        self.assertEqual(mixin.eth_format(date(2026, 12, 16), "en"), "Tahsas 7, 2019")

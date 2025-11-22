import unittest
import re
from datetime import datetime

# ----------------------------------------
# Validation functions for Project 3 inputs
# ----------------------------------------

def validate_symbol(symbol: str) -> bool:
    """
    Valid stock symbol:
    - 1 to 7 alphabetic characters
    - All capitalized (A–Z)
    """
    if not isinstance(symbol, str):
        return False
    return bool(re.fullmatch(r'[A-Z]{1,7}', symbol))


def validate_chart_type(chart_type: str) -> bool:
    """
    Chart type:
    - 1 numeric character
    - Must be '1' or '2'
    """
    if not isinstance(chart_type, str):
        return False
    return chart_type in ("1", "2")


def validate_time_series(time_series: str) -> bool:
    """
    Time series:
    - 1 numeric character
    - Must be '1', '2', '3', or '4'
    """
    if not isinstance(time_series, str):
        return False
    return time_series in ("1", "2", "3", "4")


def validate_date(date_str: str) -> bool:
    """
    Date:
    - Must be in format YYYY-MM-DD
    - Must be a valid calendar date
    """
    if not isinstance(date_str, str):
        return False
    try:
        datetime.strptime(date_str, "%Y-%m-%d")
        return True
    except ValueError:
        return False


# ----------------------------------------
# Unit tests for Project 3 inputs
# ----------------------------------------

class TestProject3Inputs(unittest.TestCase):

    # -------- symbol tests --------

    def test_symbol_valid_basic(self):
        self.assertTrue(validate_symbol("A"))
        self.assertTrue(validate_symbol("GOOG"))
        self.assertTrue(validate_symbol("TSLA"))
        self.assertTrue(validate_symbol("ABCDEFG"))  # 7 chars max

    def test_symbol_invalid_lowercase_or_mixed(self):
        self.assertFalse(validate_symbol("aapl"))     # all lowercase
        self.assertFalse(validate_symbol("AaPL"))     # mixed case
        self.assertFalse(validate_symbol("Abcdefg"))  # capital + lowercase

    def test_symbol_invalid_length_or_chars(self):
        self.assertFalse(validate_symbol(""))          # empty
        self.assertFalse(validate_symbol("TOOLONGSYM"))# > 7 characters
        self.assertFalse(validate_symbol("ABC123"))    # contains digits
        self.assertFalse(validate_symbol("ABC!"))      # contains symbol

    # -------- chart type tests --------

    def test_chart_type_valid(self):
        self.assertTrue(validate_chart_type("1"))
        self.assertTrue(validate_chart_type("2"))

    def test_chart_type_invalid(self):
        self.assertFalse(validate_chart_type("0"))
        self.assertFalse(validate_chart_type("3"))
        self.assertFalse(validate_chart_type("10"))
        self.assertFalse(validate_chart_type("A"))
        self.assertFalse(validate_chart_type(""))

    # -------- time series tests --------

    def test_time_series_valid(self):
        for val in ["1", "2", "3", "4"]:
            with self.subTest(val=val):
                self.assertTrue(validate_time_series(val))

    def test_time_series_invalid(self):
        self.assertFalse(validate_time_series("0"))
        self.assertFalse(validate_time_series("5"))
        self.assertFalse(validate_time_series("12"))
        self.assertFalse(validate_time_series("x"))
        self.assertFalse(validate_time_series(""))

    # -------- date tests (start & end use same rules) --------

    def test_date_valid_examples(self):
        self.assertTrue(validate_date("2023-01-01"))
        self.assertTrue(validate_date("2020-12-31"))
        self.assertTrue(validate_date("2024-02-29"))  # leap year valid

    def test_date_invalid_format(self):
        self.assertFalse(validate_date("01-01-2023"))   # wrong order
        self.assertFalse(validate_date("2023/01/01"))   # wrong separator
        self.assertFalse(validate_date("2023-1-1"))     # missing leading zeros
        self.assertFalse(validate_date("January 1, 2023"))
        self.assertFalse(validate_date(""))

    def test_date_invalid_values(self):
        self.assertFalse(validate_date("2023-13-01"))   # invalid month
        self.assertFalse(validate_date("2023-00-10"))   # invalid month
        self.assertFalse(validate_date("2023-02-30"))   # invalid day
        self.assertFalse(validate_date("2021-04-31"))   # April has 30 days

    # optional: non-string input safety
    def test_non_string_inputs(self):
        self.assertFalse(validate_symbol(123))
        self.assertFalse(validate_chart_type(1))
        self.assertFalse(validate_time_series(3))
        self.assertFalse(validate_date(20230101))


if __name__ == "__main__":
    unittest.main()

import unittest
import pandas as pd
import numpy as np
from expense_analysis import clean_expenses

class TestExpenseCleaning(unittest.TestCase):
    def sample(self):
        return pd.DataFrame([
            ["2026-01-01", "Food", "Lunch", 100, "Cash"],
            ["2026-01-02", "Food", "Dinner", np.nan, "UPI"],
            ["2026-01-01", "Food", "Lunch", 100, "Cash"],
        ], columns=["date", "category", "description", "amount", "payment_method"])

    def test_normal_duplicate_and_missing_value(self):
        result = clean_expenses(self.sample())
        self.assertEqual(len(result), 2)       # duplicate removed
        self.assertEqual(result["amount"].isna().sum(), 0)
        self.assertEqual(result.loc[1, "amount"], 100.0)  # category median

    def test_zero_amount_is_valid_boundary(self):
        data = self.sample().iloc[[0]].copy()
        data.loc[data.index[0], "amount"] = 0
        result = clean_expenses(data)
        self.assertEqual(result.loc[0, "amount"], 0)

    def test_empty_dataframe_boundary(self):
        empty = self.sample().iloc[0:0]
        result = clean_expenses(empty)
        self.assertTrue(result.empty)

    def test_all_amounts_missing_raises_error(self):
        data = self.sample()
        data["amount"] = np.nan
        with self.assertRaises(ValueError):
            clean_expenses(data)

    def test_negative_amount_is_treated_as_missing(self):
        data = self.sample().copy()
        data.loc[data.index[0], "amount"] = -10
        data.loc[data.index[1], "amount"] = 150
        result = clean_expenses(data)
        self.assertTrue((result["amount"] >= 0).all())
        self.assertEqual(result.loc[0, "amount"], 125.0)

if __name__ == "__main__":
    unittest.main()

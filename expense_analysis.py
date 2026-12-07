import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

def clean_expenses(df):
    """Remove exact duplicates and impute missing/invalid amounts."""
    cleaned = df.copy()
    cleaned.columns = cleaned.columns.str.strip().str.lower()

    required = {"date", "category", "description", "amount", "payment_method"}
    missing_columns = required - set(cleaned.columns)
    if missing_columns:
        raise ValueError(f"Missing required columns: {sorted(missing_columns)}")

    if cleaned.empty:
        return cleaned

    cleaned["category"] = cleaned["category"].astype("string").str.strip()
    cleaned["description"] = cleaned["description"].astype("string").str.strip()
    cleaned["amount"] = pd.to_numeric(cleaned["amount"], errors="coerce")
    cleaned = cleaned.drop_duplicates().copy()

    # Negative values are invalid; zero is allowed.
    cleaned.loc[cleaned["amount"] < 0, "amount"] = np.nan

    # Fill missing values with the median of the same category.
    cleaned["amount"] = cleaned.groupby("category")["amount"].transform(
        lambda values: values.fillna(values.median())
    )

    # If a whole category has no usable amount, use the overall median.
    if cleaned["amount"].isna().any():
        overall_median = cleaned["amount"].median()
        if pd.isna(overall_median):
            raise ValueError("Cannot impute amount: every amount is missing or invalid.")
        cleaned["amount"] = cleaned["amount"].fillna(overall_median)

    cleaned["amount"] = cleaned["amount"].round(2)
    return cleaned.reset_index(drop=True)


if __name__ == "__main__":
    expenses = pd.read_csv("expenses.csv")
    clean_data = clean_expenses(expenses)
    clean_data.to_csv("clean.csv", index=False)

    totals = clean_data.groupby("category", as_index=False)["amount"].sum()
    totals = totals.sort_values("amount", ascending=False)
    totals.to_csv("category_totals.csv", index=False)

    plt.figure(figsize=(9, 5))
    bars = plt.bar(totals["category"], totals["amount"])
    plt.title("Total Expenses by Category")
    plt.xlabel("Expense Category")
    plt.ylabel("Total Amount (₹)")
    plt.xticks(rotation=35, ha="right")
    plt.grid(axis="y", linestyle="--", alpha=0.35)
    for bar, value in zip(bars, totals["amount"]):
        plt.text(bar.get_x() + bar.get_width()/2, bar.get_height(),
                 f"₹{value:,.0f}", ha="center", va="bottom", fontsize=8)
    plt.tight_layout()
    plt.savefig("category_totals.png", dpi=160, bbox_inches="tight")
    plt.show()

# Week 1 Mini-Lab: Expense Analytics

## Objective
Create a small fictional expense dataset, clean it with Pandas, calculate category totals, and create a labelled Matplotlib bar chart.

## Files
- `expenses.csv` — original fictional data (14 rows; includes one missing amount and one exact duplicate).
- `clean.csv` — cleaned data (duplicates removed and missing amount imputed).
- `category_totals.csv` — category-wise expense totals.
- `category_totals.png` — labelled bar chart.
- `expense_analysis.py` — reusable cleaning and analysis source code.
- `test_expense_analysis.py` — automated normal and boundary tests.
- `test_results.txt` — output from the test run.
- `Week1_Expense_Analytics.ipynb` — step-by-step notebook.

## Requirements
Python 3.9 or newer, Jupyter Notebook, NumPy, Pandas, and Matplotlib.

Install packages:
```bash
python -m pip install numpy pandas matplotlib notebook
```

## Run the notebook
1. Open a terminal in this project folder.
2. Start Jupyter with `jupyter notebook`.
3. Open `Week1_Expense_Analytics.ipynb`.
4. Choose **Kernel → Restart & Run All**.

## Run the Python script and tests
```bash
python expense_analysis.py
python -m unittest test_expense_analysis.py -v
```

## Cleaning approach
1. Read `expenses.csv` into a Pandas DataFrame.
2. Standardize column names and trim category/description text.
3. Convert `amount` to numeric; invalid text becomes missing.
4. Remove exact duplicate rows using `drop_duplicates()`.
5. Treat negative amounts as invalid. A zero amount is accepted.
6. Fill a missing amount using the median for that expense category.
7. If the category has no valid amount, use the overall median. If every amount is missing, stop with a clear `ValueError`.

## Duplicate identification
The repeated record is the Food / Lunch entry dated 2026-11-03 for ₹220, paid in cash. It appears twice with identical values. `drop_duplicates()` retains one copy and removes the accidental duplicate. No rows are removed merely because two expenses have the same category or amount.

## Observations
- Original row count: 14
- Cleaned row count: 13
- Exact duplicate rows removed: 1
- Missing amounts in original data: 1
- Missing amounts after cleaning: 0
- Missing Food amount is filled with the Food category median.
- Category totals are calculated by grouping the cleaned data by `category` and summing `amount`.

## Testing evidence
Automated tests cover:
- Normal case: duplicate removal and category-median imputation.
- Boundary case: zero is a valid amount.
- Boundary case: an empty dataset returns an empty dataset.
- Error case: all amounts missing raises a clear error.
- Invalid-data case: a negative amount is treated as missing and imputed.

See `test_results.txt` for the actual test output.

## Limitations
- All records are fictional and intended only for a learning exercise.
- Median imputation is simple and may not represent the true expense.
- Exact duplicate detection only removes rows where every field matches; it cannot identify near-duplicates with slightly different descriptions or dates.
- The dataset is small, so the totals should not be treated as real financial insights.
- Currency is displayed as Indian Rupees (₹).

## Acceptance checklist
- [x] At least 12 fictional expense records.
- [x] Missing amount included and handled.
- [x] Accidental duplicate included and removed.
- [x] Original and cleaned CSV files saved.
- [x] Category-wise totals calculated and saved.
- [x] Bar chart includes title, axis labels, category names, and value labels.
- [x] README includes execution instructions, observations, and limitations.
- [x] Normal and boundary tests included and executed.

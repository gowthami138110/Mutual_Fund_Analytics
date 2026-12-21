import pandas as pd
import glob
import os

os.makedirs("data/processed", exist_ok=True)

nav_file = glob.glob("data/raw/*nav_history.csv")[0]
transaction_file = glob.glob("data/raw/*investor_transactions.csv")[0]
performance_file = glob.glob("data/raw/*scheme_performance.csv")[0]

#cleaning NAV history

nav = pd.read_csv(nav_file)

nav["date"] = pd.to_datetime(nav["date"], errors="coerce")
nav["nav"] = pd.to_numeric(nav["nav"], errors="coerce")

nav = nav.dropna(subset=["amfi_code", "date", "nav"])
nav = nav[nav["nav"] > 0]

nav = nav.sort_values(["amfi_code", "date"])
nav = nav.drop_duplicates(subset=["amfi_code", "date"])

#cleaning investor transactions

transactions = pd.read_csv(transaction_file)

transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"], errors="coerce"
)

transactions["transaction_type"] = (
    transactions["transaction_type"].astype(str).str.strip().str.lower()
)

type_mapping = {
    "sip": "SIP",
    "lumpsum": "Lumpsum",
    "lump sum": "Lumpsum",
    "redemption": "Redemption"
}

transactions["transaction_type"] = (
    transactions["transaction_type"].map(type_mapping)
)

transactions["amount_inr"] = pd.to_numeric(
    transactions["amount_inr"], errors="coerce"
)

transactions = transactions.dropna(
    subset=["transaction_date", "transaction_type", "amount_inr"]
)

transactions = transactions[transactions["amount_inr"] > 0]

transactions["kyc_status"] = (
    transactions["kyc_status"].astype(str).str.strip().str.title()
)

valid_kyc = ["Verified", "Pending", "Rejected"]

transactions = transactions[
    transactions["kyc_status"].isin(valid_kyc)
]

# cleaning scheme performance

performance = pd.read_csv(performance_file)

numeric_columns = [
    "return_1yr_pct",
    "return_3yr_pct",
    "return_5yr_pct",
    "benchmark_3yr_pct",
    "alpha",
    "beta",
    "sharpe_ratio",
    "sortino_ratio",
    "std_dev_ann_pct",
    "max_drawdown_pct",
    "aum_crore",
    "expense_ratio_pct",
    "morningstar_rating"
]

for col in numeric_columns:
    performance[col] = pd.to_numeric(
        performance[col], errors="coerce"
    )

performance["expense_ratio_flag"] = (
    (performance["expense_ratio_pct"] < 0.1) |
    (performance["expense_ratio_pct"] > 2.5)
)

# saving the cleaned files

nav.to_csv("data/processed/clean_nav_history.csv", index=False)

transactions.to_csv(
    "data/processed/clean_investor_transactions.csv",
    index=False
)

performance.to_csv(
    "data/processed/clean_scheme_performance.csv",
    index=False
)

print("DAY 2 DATA CLEANING COMPLETED")

print("NAV rows:", len(nav))
print("Transaction rows:", len(transactions))
print("Performance rows:", len(performance))

print("Expense ratio anomalies:")
print(performance[
    performance["expense_ratio_flag"]
][["scheme_name", "expense_ratio_pct"]])

print("All cleaned files saved in data/processed/")

import pandas as pd
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROCESSED = BASE / "data" / "processed"
RAW = BASE / "data" / "raw"

DB_PATH = BASE / "bluestock_mf.db"
SCHEMA_PATH = BASE / "sql" / "schema.sql"

# Read cleaned datasets
nav = pd.read_csv(PROCESSED / "clean_nav_history.csv")
transactions = pd.read_csv(PROCESSED / "clean_investor_transactions.csv")
performance = pd.read_csv(PROCESSED / "clean_scheme_performance.csv")


nav["date"] = pd.to_datetime(nav["date"]).dt.strftime("%Y-%m-%d")
transactions["transaction_date"] = pd.to_datetime(
    transactions["transaction_date"]
).dt.strftime("%Y-%m-%d")


fund_master = None

for file in RAW.glob("*.csv"):
    try:
        temp = pd.read_csv(file, nrows=5)
        if {"amfi_code", "scheme_name", "fund_house"}.issubset(temp.columns):
            fund_master = pd.read_csv(file)
            print("Fund master found:", file.name)
            break
    except Exception:
        continue


if fund_master is None:
    print("Fund master not found. Using performance data for fund details.")
    fund_master = performance.copy()


fund_columns = [
    "amfi_code", "scheme_name", "fund_house",
    "category", "sub_category", "plan", "risk_grade"
]

for col in fund_columns:
    if col not in fund_master.columns:
        fund_master[col] = None

dim_fund = fund_master[fund_columns].drop_duplicates("amfi_code")


all_dates = pd.concat([
    nav["date"],
    transactions["transaction_date"]
]).dropna().unique()

dim_date = pd.DataFrame({"date": sorted(all_dates)})
date_values = pd.to_datetime(dim_date["date"])
dim_date["year"] = date_values.dt.year
dim_date["month"] = date_values.dt.month
dim_date["day"] = date_values.dt.day


conn = sqlite3.connect(DB_PATH)
conn.execute("PRAGMA foreign_keys = ON")


with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
    conn.executescript(file.read())

dim_fund.to_sql("dim_fund", conn, if_exists="append", index=False)
dim_date.to_sql("dim_date", conn, if_exists="append", index=False)


nav[["amfi_code", "date", "nav"]].to_sql(
    "fact_nav", conn, if_exists="append", index=False
)

transactions.to_sql(
    "fact_transactions", conn, if_exists="append", index=False
)


performance_columns = [
    "amfi_code", "return_1yr_pct", "return_3yr_pct",
    "return_5yr_pct", "benchmark_3yr_pct", "alpha", "beta",
    "sharpe_ratio", "sortino_ratio", "std_dev_ann_pct",
    "max_drawdown_pct", "expense_ratio_pct",
    "morningstar_rating", "risk_grade"
]

available = [
    col for col in performance_columns if col in performance.columns
]

performance[available].to_sql(
    "fact_performance", conn, if_exists="append", index=False
)


if "aum_crore" in performance.columns:
    performance[["amfi_code", "aum_crore"]].to_sql(
        "fact_aum", conn, if_exists="append", index=False
    )


print("\nDATABASE ROW COUNTS")

for table in [
    "dim_fund", "dim_date", "fact_nav",
    "fact_transactions", "fact_performance", "fact_aum"
]:
    count = conn.execute(
        f"SELECT COUNT(*) FROM {table}"
    ).fetchone()[0]
    print(f"{table}: {count}")

print("\nDatabase created:", DB_PATH.name)

conn.close()
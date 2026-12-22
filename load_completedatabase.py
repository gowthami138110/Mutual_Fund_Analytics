import pandas as pd
import sqlite3
from pathlib import Path

BASE = Path(__file__).resolve().parent
PROCESSED = BASE / "data" / "processed"

DB_PATH = BASE / "bluestock_mf_complete.db"
SCHEMA_PATH = BASE / "sql" / "schema_complete.sql"

# Read all 10 cleaned datasets
fund = pd.read_csv(PROCESSED / "clean_fund_master.csv")
nav = pd.read_csv(PROCESSED / "clean_nav_history.csv")
transactions = pd.read_csv(PROCESSED / "clean_investor_transactions.csv")
performance = pd.read_csv(PROCESSED / "clean_scheme_performance.csv")
aum = pd.read_csv(PROCESSED / "clean_aum_by_fund_house.csv")
sip = pd.read_csv(PROCESSED / "clean_monthly_sip_inflows.csv")
category = pd.read_csv(PROCESSED / "clean_category_inflows.csv")
folios = pd.read_csv(PROCESSED / "clean_industry_folio_count.csv")
portfolio = pd.read_csv(PROCESSED / "clean_portfolio_holdings.csv")
benchmark = pd.read_csv(PROCESSED / "clean_benchmark_indices.csv")

# Standardize date columns
def clean_date(df, column):
    df[column] = pd.to_datetime(
        df[column], errors="coerce"
    ).dt.strftime("%Y-%m-%d")

clean_date(nav, "date")
clean_date(transactions, "transaction_date")
clean_date(aum, "date")
clean_date(benchmark, "date")
clean_date(portfolio, "portfolio_date")

# Build date dimension
date_series = pd.concat([
    nav["date"],
    transactions["transaction_date"],
    aum["date"],
    benchmark["date"],
    portfolio["portfolio_date"]
]).dropna().drop_duplicates()

dim_date = pd.DataFrame({
    "date": sorted(date_series.unique())
})

dates = pd.to_datetime(dim_date["date"])
dim_date["year"] = dates.dt.year
dim_date["month"] = dates.dt.month
dim_date["day"] = dates.dt.day

# Connect to the new database
conn = sqlite3.connect(DB_PATH)

try:
    # Remove existing tables so rerunning the script
    # does not append duplicate records.
    conn.execute("PRAGMA foreign_keys = OFF")

    tables = [
        "fact_nav",
        "fact_transactions",
        "fact_performance",
        "fact_aum_house",
        "fact_sip_inflows",
        "fact_category_inflows",
        "fact_industry_folios",
        "fact_portfolio_holdings",
        "fact_benchmark_indices",
        "dim_date",
        "dim_fund"
    ]

    for table in tables:
        conn.execute(f"DROP TABLE IF EXISTS {table}")

    
    with open(SCHEMA_PATH, "r", encoding="utf-8") as file:
        conn.executescript(file.read())

    
    fund.to_sql("dim_fund", conn, if_exists="append", index=False)
    dim_date.to_sql("dim_date", conn, if_exists="append", index=False)

    
    nav.to_sql("fact_nav", conn, if_exists="append", index=False)

    transactions.to_sql(
        "fact_transactions", conn, if_exists="append", index=False
    )
    performance_columns = [
    "amfi_code",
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
    "morningstar_rating",
    "risk_grade",
    "expense_ratio_flag"
]
    performance[performance_columns].to_sql(
        "fact_performance", conn, if_exists="append", index=False
    )

    aum.to_sql(
        "fact_aum_house", conn, if_exists="append", index=False
    )

    sip.to_sql(
        "fact_sip_inflows", conn, if_exists="append", index=False
    )

    category = category.rename(columns={"net_inflow_crore": "net_flow_crore"})
    
    category.to_sql(
        "fact_category_inflows", conn, if_exists="append", index=False
    )

    folios.to_sql(
        "fact_industry_folios", conn, if_exists="append", index=False
    )

    portfolio.to_sql(
        "fact_portfolio_holdings", conn, if_exists="append", index=False
    )

    benchmark.to_sql(
        "fact_benchmark_indices", conn, if_exists="append", index=False
    )

    conn.commit()

    print("\nDATABASE LOADING COMPLETED")
    print("\nTABLE ROW COUNTS")

    for table in ["dim_fund", "dim_date"] + tables[:-2]:
        count = conn.execute(
            f"SELECT COUNT(*) FROM {table}"
        ).fetchone()[0]
        print(f"{table}: {count}")

    print("\nDatabase created:", DB_PATH.name)

except Exception:
    conn.rollback()
    raise

finally:
    conn.close()
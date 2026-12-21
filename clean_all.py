import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")
processed_folder = Path("data/processed")

processed_folder.mkdir(parents=True, exist_ok=True)

datasets = {
    "fund_master": ("-01_fund_master.csv", ["launch_date"]),
    "aum_by_fund_house": ("-03_aum_by_fund_house.csv", ["date"]),
    "monthly_sip_inflows": ("-04_monthly_sip_inflows.csv", []),
    "category_inflows": ("-05_category_inflows.csv", []),
    "industry_folio_count": ("-06_industry_folio_count.csv", []),
    "portfolio_holdings": ("-09_portfolio_holdings.csv", ["portfolio_date"]),
    "benchmark_indices": ("-10_benchmark_indices.csv", ["date"])
}

numeric_columns = {
    "fund_master": [
        "expense_ratio_pct", "exit_load_pct",
        "min_sip_amount", "min_lumpsum_amount"
    ],
    "aum_by_fund_house": [
        "aum_lakh_crore", "aum_crore", "num_schemes"
    ],
    "monthly_sip_inflows": [
        "sip_inflow_crore", "active_sip_accounts_crore",
        "new_sip_accounts_lakh", "sip_aum_lakh_crore",
        "yoy_growth_pct"
    ],
    "category_inflows": ["net_inflow_crore"],
    "industry_folio_count": [
        "total_folios_crore", "equity_folios_crore",
        "debt_folios_crore", "hybrid_folios_crore",
        "others_folios_crore"
    ],
    "portfolio_holdings": [
       "amfi_code","stock_symbol","stock_name","sector", "weight_pct", "market_value_cr", "current_price_inr","portfolio_date",
    ],
    "benchmark_indices": ["date", "index_name", "close_value"]
}

for dataset, (pattern, date_columns) in datasets.items():

    matches = list(raw_folder.glob(f"*{pattern}"))

    if len(matches) != 1:
        raise FileNotFoundError(
            f"Expected one file for {dataset}, found {len(matches)}"
        )

    file = matches[0]
    df = pd.read_csv(file)

    print(f"\nCleaning: {file.name}")
    original_rows = len(df)

    for col in df.select_dtypes(include="object").columns:
        df[col] = df[col].str.strip()

    for col in date_columns:
        df[col] = pd.to_datetime(df[col], errors="coerce")

    for col in numeric_columns[dataset]:
        df[col] = pd.to_numeric(df[col], errors="coerce")


    duplicates = df.duplicated().sum()
    df = df.drop_duplicates()

    
    output_file = processed_folder / f"clean_{dataset}.csv"
    df.to_csv(output_file, index=False)

    print("Original rows:", original_rows)
    print("Duplicate rows removed:", duplicates)
    print("Final rows:", len(df))
    print("Missing values after cleaning:")
    print(df.isnull().sum())
    print("Saved:", output_file)

print("\nAll seven datasets processed successfully!")
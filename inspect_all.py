import pandas as pd
from pathlib import Path

raw_folder = Path("data/raw")

already_cleaned = [
    "1788499983331-4389156d-02_nav_history.csv",
    "1788499980509-304c1255-08_investor_transactions.csv",
    "1788499985420-bb134abf-07_scheme_performance.csv"
]

for file in raw_folder.glob("*.csv"):

    if any(name in file.name for name in already_cleaned):
        print("Skipping already-cleaned file:", file.name)
        continue

    print("\n" + "=" * 60)
    print("FILE:", file.name)

    df = pd.read_csv(file)

    print("Shape:", df.shape)
    print("\nColumns:")
    print(df.columns.tolist())

    print("\nData types:")
    print(df.dtypes)

    print("\nMissing values:")
    print(df.isnull().sum())

    print("\nDuplicate rows:", df.duplicated().sum())

    print("\nFirst 3 rows:")
    print(df.head(3))
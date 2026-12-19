import pandas as pd

df = pd.read_csv("data/raw/1788499983024-b042c300-01_fund_master.csv")

print("\nTotal Rows and Columns:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nUnique Values:")
for col in df.columns:
    print("\n", col)
    print(df[col].nunique())
    print("\nUnique Fund Houses:")
print(df["fund_house"].unique())

print("\nUnique Categories:")
print(df["category"].unique())

print("\nUnique Subcategories:")
print(df["sub_category"].unique())

print("\nUnique Risk Categories:")
print(df["risk_category"].unique())


fund_master = pd.read_csv(
    "data/raw/1788499983024-b042c300-01_fund_master.csv"
)

nav_history = pd.read_csv(
    "data/raw/1788499983331-4389156d-02_nav_history.csv"
)

print("\nFund Master Columns:")
print(fund_master.columns.tolist())

print("\nNAV History Columns:")
print(nav_history.columns.tolist())


fund_codes = set(
    fund_master["amfi_code"].dropna().astype(str).str.strip()
)

nav_codes = set(
    nav_history["amfi_code"].dropna().astype(str).str.strip()
)

common_codes = fund_codes.intersection(nav_codes)

missing_in_nav = fund_codes - nav_codes
extra_in_nav = nav_codes - fund_codes

print("\n===== SCHEME CODE VALIDATION =====")

print("Total Fund Master Codes:", len(fund_codes))
print("Total NAV History Codes:", len(nav_codes))
print("Matching Scheme Codes:", len(common_codes))

print("\nCodes Missing in NAV History:")
print(missing_in_nav)

print("\nExtra Codes in NAV History:")
print(extra_in_nav)

print("\nValidation Completed!")


import os
folder="data/raw"
print("\n===== FINAL DATA QUALITY SUMMARY =====")

for file in os.listdir(folder):
    if file.lower().endswith(".csv"):
        path = os.path.join(folder, file)
        data = pd.read_csv(path)

        print("\nDataset:", file)
        print("Rows and Columns:", data.shape)
        print("Total Missing Values:", data.isnull().sum().sum())
        print("Duplicate Records:", data.duplicated().sum())
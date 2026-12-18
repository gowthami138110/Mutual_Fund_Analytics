import requests
import pandas as pd
import os

# Mutual fund scheme codes
schemes = {
    "SBI Bluechip": 119551,
    "HDFC Top 100": 125497,
    "ICICI Bluechip": 120503,
    "Nippon Large Cap": 118632,
    "Axis Bluechip": 119092,
    "Kotak Bluechip": 120841
}

os.makedirs("data/raw/live_nav", exist_ok=True)

for fund_name, scheme_code in schemes.items():
    url = f"https://api.mfapi.in/mf/{scheme_code}"

    try:
        response = requests.get(url, timeout=30)
        response.raise_for_status()

        data = response.json()
        nav_df = pd.DataFrame(data["data"])

        nav_df["scheme_code"] = scheme_code
        nav_df["fund_name"] = fund_name

        filename = f"data/raw/live_nav/{scheme_code}_nav.csv"
        nav_df.to_csv(filename, index=False)

        print(f"Successfully fetched: {fund_name}")
        print(nav_df.head())

    except Exception as e:
        print(f"Error fetching {fund_name}: {e}")
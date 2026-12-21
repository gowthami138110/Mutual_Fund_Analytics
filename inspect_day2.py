import pandas as pd
files = ["1788499983331-4389156d-02_nav_history.csv", "1788499980509-304c1255-08_investor_transactions.csv", "1788499985420-bb134abf-07_scheme_performance.csv"]

for file in files:
    path = f"data/raw/{file}"
    df = pd.read_csv(path)     

    print ("\n" + "=" * 60)
    print("DATASET:",file)
    print("SHAPE:",df.shape)

    print("\nCOLUMNS:")
    print(df.columns.tolist())

    print("\nDATA TYPES:")
    print(df.dtypes)

    print("\nFIRST 5 RECORDS:")
    print(df.head())
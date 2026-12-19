**Mutual Fund Analytics ---- Data Quality Report**

**1.Project Overview**
- This report summarizes the data ingestion and validation performed for the Mutual Fund Analytics project.

**2.Data Set Information**
- Total datasets downloaded: 10
- Data format: CSV
- Data loaded using: Python Pandas
- Main dataset: fund_master.csv
- Main dataset dimensions: 40 rows × 15 columns

**3.Fund Master Analysis**
- Unique fund houses: 10
- Unique categories: 2
- Unique subcategories: 12
- Unique risk categories: 5

**4.Scheme Code Validation**
- Fund Master scheme codes: 40
- NAV History scheme codes: 40
- Matching scheme codes: 40
- Missing codes in NAV History: 0
- Extra codes in NAV History: 0

Result: Scheme code validation completed successfully.

**5.Live NAV Fetching**
Live NAV data was successfully fetched for six mutual fund schemes:
1.SBI Bluechip
2.HDFC Top 100
3.ICICI Bluechip
4.Nippon Large Cap
5.Axis Bluechip
6.Kotak Bluechip


**6.AMFI Scheme Code Understanding**

AMFI scheme codes are numeric identifiers used to identify mutual fund schemes.

Examples:
- HDFC Top 100 Direct: 125497
- SBI Bluechip: 119551
- ICICI Bluechip: 120503
- Nippon Large Cap: 118632
- Axis Bluechip: 119092
- Kotak Bluechip: 120841

These scheme codes are used in MFAPI URLs to retrieve scheme details and historical NAV data.

Example API:
https://api.mfapi.in/mf/125497

The scheme code identifies the scheme; it does not encode the fund house or risk category.

**7.AMFI Code Validation Result**

All 40 scheme codes in fund_master were found in nav_history.

- Matching codes: 40
- Missing codes: 0
- Extra codes: 0

Result: Successful validation.

**8.Data Quality Findings**

Dataset Inspection
- All 10 CSV datasets were loaded using Python Pandas.
- Dataset dimensions were inspected using `.shape`.
- Column data types were inspected using `.dtypes`.
- First five records were inspected using `.head()`.

Missing Values
- Missing values were checked in each dataset using `.isnull().sum()`.
- The total missing-value counts are to be recorded based on the final data quality check.

Duplicate Records
- Duplicate records were checked using `.duplicated().sum()`.
- The duplicate counts are to be recorded based on the final data quality check.

Scheme Code Consistency
- All 40 scheme codes in fund_master were found in nav_history.
- No missing scheme codes were identified.
- No extra scheme codes were identified.

**Conclusion**
Initial dataset inspection and scheme code validation were completed successfully. Missing values and duplicate records were checked to identify potential data quality issues.Data ingestion, initial fund master exploration, scheme code validation, and live NAV fetching have been completed successfully.
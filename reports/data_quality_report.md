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

**6.Conclusion**
Data ingestion, initial fund master exploration, scheme code validation, and live NAV fetching have been completed successfully.

Further data quality checks, including missing values and duplicate records across all datasets, can be documented as they are completed.

# Mutual Fund Analytics – Data Dictionary

## 1. Project Overview

This data dictionary describes the database structure used in the Mutual Fund Analytics project.

**Database name:** `bluestock_mf_complete.db`

**Database type:** SQLite

**Total tables:** 11

The database contains mutual fund details, NAV history, investor transactions, scheme performance, AUM, SIP inflows, category inflows, industry folios, portfolio holdings and benchmark index information.

## 2. Database Tables

### 2.1 dim_fund

**Purpose:** Stores the master information of mutual fund schemes.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Unique mutual fund scheme identifier (Primary Key). |
| fund_house | TEXT | Name of the mutual fund company. |
| scheme_name | TEXT | Name of the mutual fund scheme. |
| category | TEXT | Main category of the scheme. |
| sub_category | TEXT | Subcategory of the scheme. |
| plan | TEXT | Scheme plan information. |
| launch_date | TEXT | Scheme launch date. |
| benchmark | TEXT | Benchmark associated with the scheme. |
| expense_ratio_pct | REAL | Scheme expense ratio in percentage. |
| exit_load_pct | REAL | Exit load in percentage. |
| min_sip_amount | REAL | Minimum SIP investment amount. |
| min_lumpsum_amount | REAL | Minimum lump-sum investment amount. |
| fund_manager | TEXT | Name of the fund manager. |
| risk_category | TEXT | Risk classification of the scheme. |
| sebi_category_code | TEXT | SEBI category code. |

### 2.2 dim_date

**Purpose:** Stores date-related information for analysis.

| Column | Data Type | Description |
|---|---|---|
| date | TEXT | Unique calendar date (Primary Key). |
| year | INTEGER | Calendar year. |
| month | INTEGER | Calendar month. |
| day | INTEGER | Day of the month. |

### 2.3 fact_nav

**Purpose:** Stores historical Net Asset Value (NAV) information for mutual fund schemes.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Mutual fund scheme identifier (Foreign Key). |
| date | TEXT | NAV date (Foreign Key). |
| nav | REAL | Net Asset Value of the scheme. |

### 2.4 fact_transactions

**Purpose:** Stores investor transaction details.

| Column | Data Type | Description |
|---|---|---|
| transaction_id | INTEGER | Unique transaction identifier (Primary Key). |
| investor_id | TEXT | Investor identifier. |
| transaction_date | TEXT | Date of the transaction (Foreign Key). |
| amfi_code | INTEGER | Mutual fund scheme identifier (Foreign Key). |
| transaction_type | TEXT | Type of transaction, such as SIP, Lumpsum or Redemption. |
| amount_inr | REAL | Transaction amount in Indian Rupees. |
| state | TEXT | Investor's state. |
| city | TEXT | Investor's city. |
| city_tier | TEXT | City classification. |
| age_group | TEXT | Investor age group. |
| gender | TEXT | Investor gender field. |
| annual_income_lakh | REAL | Annual income in lakh rupees. |
| payment_mode | TEXT | Mode of payment. |
| kyc_status | TEXT | Investor KYC verification status. |

### 2.5 fact_performance

**Purpose:** Stores mutual fund performance and risk-related metrics.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Mutual fund scheme identifier (Primary Key and Foreign Key). |
| return_1yr_pct | REAL | One-year return percentage. |
| return_3yr_pct | REAL | Three-year return percentage. |
| return_5yr_pct | REAL | Five-year return percentage. |
| benchmark_3yr_pct | REAL | Three-year benchmark return percentage. |
| alpha | REAL | Alpha performance metric. |
| beta | REAL | Beta risk metric. |
| sharpe_ratio | REAL | Sharpe ratio. |
| sortino_ratio | REAL | Sortino ratio. |
| std_dev_ann_pct | REAL | Annualised standard deviation percentage. |
| max_drawdown_pct | REAL | Maximum drawdown percentage. |
| aum_crore | REAL | Assets under management in crore rupees. |
| expense_ratio_pct | REAL | Expense ratio percentage. |
| morningstar_rating | REAL | Morningstar rating. |
| risk_grade | TEXT | Risk grade of the scheme. |
| expense_ratio_flag | INTEGER | Indicator for unusual expense ratio values. |

### 2.6 fact_aum_house

**Purpose:** Stores assets under management information by fund house and date.

| Column | Data Type | Description |
|---|---|---|
| date | TEXT | AUM reporting date (Foreign Key). |
| fund_house | TEXT | Name of the mutual fund company. |
| aum_lakh_crore | REAL | AUM in lakh crore rupees. |
| aum_crore | REAL | AUM in crore rupees. |
| num_schemes | INTEGER | Number of schemes managed by the fund house. |

### 2.7 fact_sip_inflows

**Purpose:** Stores monthly Systematic Investment Plan (SIP) information.

| Column | Data Type | Description |
|---|---|---|
| month | TEXT | Reporting month (Primary Key). |
| sip_inflow_crore | REAL | Monthly SIP inflow in crore rupees. |
| active_sip_accounts_crore | REAL | Number of active SIP accounts in crore. |
| new_sip_accounts_lakh | REAL | Number of new SIP accounts in lakh. |
| sip_aum_lakh_crore | REAL | SIP AUM in lakh crore rupees. |
| yoy_growth_pct | REAL | Year-on-year growth percentage. |

### 2.8 fact_category_inflows

**Purpose:** Stores monthly net inflows for different mutual fund categories.

| Column | Data Type | Description |
|---|---|---|
| month | TEXT | Reporting month. |
| category | TEXT | Mutual fund category. |
| net_flow_crore | REAL | Net inflow in crore rupees. |

### 2.9 fact_industry_folios

**Purpose:** Stores monthly mutual fund industry folio information.

| Column | Data Type | Description |
|---|---|---|
| month | TEXT | Reporting month (Primary Key). |
| total_folios_crore | REAL | Total industry folios in crore. |
| equity_folios_crore | REAL | Equity folios in crore. |
| debt_folios_crore | REAL | Debt folios in crore. |
| hybrid_folios_crore | REAL | Hybrid folios in crore. |
| others_folio_crore | REAL | Other-category folios in crore. |

### 2.10 fact_portfolio_holdings

**Purpose:** Stores mutual fund portfolio holdings and stock allocation details.

| Column | Data Type | Description |
|---|---|---|
| amfi_code | INTEGER | Mutual fund scheme identifier (Foreign Key). |
| stock_symbol | TEXT | Stock market symbol. |
| stock_name | TEXT | Name of the stock. |
| sector | TEXT | Industry sector of the stock. |
| weight_pct | REAL | Stock weight in the portfolio percentage. |
| market_value_cr | REAL | Market value in crore rupees. |
| current_price_inr | REAL | Current stock price in Indian Rupees. |
| portfolio_date | TEXT | Portfolio reporting date. |

### 2.11 fact_benchmark_indices

**Purpose:** Stores historical benchmark index closing values.

| Column | Data Type | Description |
|---|---|---|
| date | TEXT | Benchmark reporting date. |
| index_name | TEXT | Name of the benchmark index. |
| close_value | REAL | Closing value of the index. |

## 3. Database Relationships

The database uses a dimensional structure with two dimension tables and nine fact tables.

- `dim_fund` connects with `fact_nav`, `fact_transactions`, `fact_performance` and `fact_portfolio_holdings` through `amfi_code`.
- `dim_date` connects with `fact_nav`, `fact_transactions` and `fact_aum_house` through `date` or `transaction_date`.
- `fact_sip_inflows`, `fact_category_inflows` and `fact_industry_folios` contain monthly information.
- `fact_benchmark_indices` stores benchmark index information by date and index name.

## 4. Data Quality Notes

- All 10 source CSV datasets were cleaned before loading.
- Duplicate and invalid records were handled during cleaning.
- Date and numeric fields were converted to appropriate formats.
- Missing year-on-year SIP growth values were retained as NULL where unavailable.
- The category inflow source column `net_inflow_crore` was renamed to `net_flow_crore` to match the database schema.
- The expense ratio flag identifies unusual expense ratio values.

## 5. Conclusion

This database supports analysis of mutual fund performance, investor transactions, NAV trends, SIP growth, fund-house AUM, category inflows, portfolio allocation and benchmark performance.
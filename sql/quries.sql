SELECT f.scheme_name, a.aum_crore
FROM fact_aum a
JOIN dim_fund f ON a.amfi_code = f.amfi_code
ORDER BY a.aum_crore DESC
LIMIT 5;


SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 4) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;


WITH yearly_sip AS (
    SELECT
        strftime('%Y', transaction_date) AS year,
        SUM(amount_inr) AS sip_amount
    FROM fact_transactions
    WHERE LOWER(transaction_type) = 'sip'
    GROUP BY year
)
SELECT
    year,
    sip_amount,
    ROUND(
        (sip_amount - LAG(sip_amount) OVER (ORDER BY year))
        * 100.0 /
        NULLIF(LAG(sip_amount) OVER (ORDER BY year), 0),
        2
    ) AS yoy_growth_pct
FROM yearly_sip;


SELECT
    state,
    COUNT(*) AS transaction_count,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY state
ORDER BY total_amount DESC;


SELECT
    f.scheme_name,
    p.expense_ratio_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
WHERE p.expense_ratio_pct < 1
ORDER BY p.expense_ratio_pct;


SELECT
    f.scheme_name,
    p.return_3yr_pct
FROM fact_performance p
JOIN dim_fund f ON p.amfi_code = f.amfi_code
ORDER BY p.return_3yr_pct DESC
LIMIT 10;

SELECT
    risk_grade,
    COUNT(*) AS fund_count
FROM dim_fund
GROUP BY risk_grade
ORDER BY fund_count DESC;


SELECT
    payment_mode,
    COUNT(*) AS transaction_count,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY payment_mode
ORDER BY total_amount DESC;


SELECT
    kyc_status,
    COUNT(*) AS investor_transactions
FROM fact_transactions
GROUP BY kyc_status;


SELECT
    strftime('%Y-%m', transaction_date) AS month,
    COUNT(*) AS transaction_count,
    SUM(amount_inr) AS total_amount
FROM fact_transactions
GROUP BY month
ORDER BY month;
-- 1. Top 5 mutual funds by AUM
SELECT
    d.scheme_name,
    d.fund_house,
    p.aum_crore
FROM dim_fund d
JOIN fact_performance p
    ON d.amfi_code = p.amfi_code
ORDER BY p.aum_crore DESC
LIMIT 5;


-- 2. Monthly average NAV trend
SELECT
    strftime('%Y-%m', date) AS month,
    ROUND(AVG(nav), 2) AS average_nav
FROM fact_nav
GROUP BY month
ORDER BY month;


-- 3. Monthly SIP inflow trend
SELECT
    month,
    sip_inflow_crore,
    yoy_growth_pct
FROM fact_sip_inflows
ORDER BY month;


-- 4. Category-wise total net inflows
SELECT
    category,
    ROUND(SUM(net_flow_crore), 2) AS total_net_inflow_crore
FROM fact_category_inflows
GROUP BY category
ORDER BY total_net_inflow_crore DESC;


-- 5. Latest fund-house-wise AUM
SELECT
    fund_house,
    aum_crore,
    num_schemes
FROM fact_aum_house
WHERE date = (
    SELECT MAX(date)
    FROM fact_aum_house
)
ORDER BY aum_crore DESC;


-- 6. Top 10 funds by 3-year returns
SELECT
    d.scheme_name,
    d.fund_house,
    p.return_3yr_pct
FROM dim_fund d
JOIN fact_performance p
    ON d.amfi_code = p.amfi_code
WHERE p.return_3yr_pct IS NOT NULL
ORDER BY p.return_3yr_pct DESC
LIMIT 10;


-- 7. Investor transactions by state
SELECT
    state,
    COUNT(*) AS total_transactions,
    ROUND(SUM(amount_inr), 2) AS total_amount_inr
FROM fact_transactions
GROUP BY state
ORDER BY total_amount_inr DESC;


-- 8. Portfolio holdings by sector
SELECT
    sector,
    COUNT(*) AS total_holdings,
    ROUND(SUM(market_value_cr), 2) AS total_market_value_cr,
    ROUND(AVG(weight_pct), 2) AS average_weight_pct
FROM fact_portfolio_holdings
GROUP BY sector
ORDER BY total_market_value_cr DESC;


-- 9. Monthly industry folio growth
SELECT
    month,
    total_folios_crore,
    ROUND(
        total_folios_crore -
        LAG(total_folios_crore) OVER (ORDER BY month),
        4
    ) AS monthly_folio_growth
FROM fact_industry_folios
ORDER BY month;


-- 10. Benchmark index daily percentage change
SELECT
    date,
    index_name,
    close_value,
    ROUND(
        (close_value - LAG(close_value) OVER (
            PARTITION BY index_name ORDER BY date
        )) * 100.0 /
        NULLIF(LAG(close_value) OVER (
            PARTITION BY index_name ORDER BY date
        ), 0),
        2
    ) AS daily_return_pct
FROM fact_benchmark_indices
ORDER BY index_name, date;
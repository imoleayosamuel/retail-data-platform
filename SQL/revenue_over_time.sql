
-- BUSINESS ANALYSIS 1: REVENUE OVER TIME
-- Purpose: Analyse monthly revenue and compare it with the previous month.

WITH monthly_revenue AS (
    SELECT
        DATE_TRUNC('month', order_date::timestamp) AS sales_month,
        COUNT(DISTINCT order_id) AS total_orders,
        SUM(quantity * unit_price) AS gross_revenue,
        SUM(
            quantity * unit_price *
            COALESCE(discount_pct, 0) / 100.0
        ) AS discount_amount,
        SUM(
            quantity * unit_price *
            (1 - COALESCE(discount_pct, 0) / 100.0)
        ) AS net_revenue
    FROM analytics.fact_sales
    GROUP BY 1
),

revenue_comparison AS (
    SELECT
        *,
        LAG(net_revenue) OVER (
            ORDER BY sales_month
        ) AS previous_month_revenue
    FROM monthly_revenue
)

SELECT
    sales_month,
    total_orders,
    gross_revenue,
    discount_amount,
    net_revenue,
    previous_month_revenue,
    net_revenue - previous_month_revenue AS revenue_change,
    ROUND(
        (
            (
                (net_revenue - previous_month_revenue)
                / NULLIF(previous_month_revenue, 0)
            ) * 100
        )::numeric,
        2
    ) AS revenue_change_pct
FROM revenue_comparison
ORDER BY sales_month;



-- BUSINESS ANALYSIS 4: MONTHLY ORDERS AND AVERAGE ORDER VALUE
-- Purpose: Measure monthly order volume and average order value.

WITH order_totals AS (
    SELECT
        order_id,
        DATE_TRUNC('month', order_date::timestamp) AS order_month,
        SUM(
            quantity * unit_price *
            (1 - COALESCE(discount_pct, 0) / 100.0)
        ) AS order_value
    FROM fact_sales
    GROUP BY
        order_id,
        DATE_TRUNC('month', order_date::timestamp)
)

SELECT
    order_month,
    COUNT(DISTINCT order_id) AS total_orders,
    SUM(order_value) AS total_revenue,
    AVG(order_value) AS average_order_value
FROM order_totals
GROUP BY order_month
ORDER BY order_month;


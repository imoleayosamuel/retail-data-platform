
-- BUSINESS ANALYSIS 5: NEW VS RETURNING CUSTOMERS
-- Purpose: Track customer acquisition and repeat purchasing each month.

WITH customer_first_purchase AS (
    SELECT
        customer_id,
        MIN(DATE_TRUNC('month', order_date::timestamp)) AS first_purchase_month
    FROM analytics.fact_sales
    GROUP BY customer_id
),

monthly_customer_activity AS (
    SELECT DISTINCT
        customer_id,
        DATE_TRUNC('month', order_date::timestamp) AS activity_month
    FROM analytics.fact_sales
)

SELECT
    a.activity_month,
    COUNT(DISTINCT a.customer_id) AS total_active_customers,

    COUNT(DISTINCT a.customer_id) FILTER (
        WHERE f.first_purchase_month = a.activity_month
    ) AS new_customers,

    COUNT(DISTINCT a.customer_id) FILTER (
        WHERE f.first_purchase_month < a.activity_month
    ) AS returning_customers

FROM monthly_customer_activity AS a
JOIN customer_first_purchase AS f
    ON a.customer_id = f.customer_id

GROUP BY a.activity_month
ORDER BY a.activity_month;


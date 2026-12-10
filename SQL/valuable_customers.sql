
-- BUSINESS ANALYSIS 3: CUSTOMER LIFETIME VALUE TIERS
-- Purpose: Classify customers into Gold, Silver and Bronze tiers.

WITH customer_value AS (
    SELECT
        c.customer_id,
        c.first_name,
        c.last_name,
        COUNT(DISTINCT f.order_id) AS total_orders,
        SUM(f.quantity) AS total_items_purchased,
        SUM(f.quantity * f.unit_price) AS total_spent,
        AVG(f.quantity * f.unit_price) AS average_line_value
    FROM analytics.fact_sales AS f
    LEFT JOIN analytics.dim_customers AS c
        ON f.customer_id = c.customer_id
    GROUP BY
        c.customer_id,
        c.first_name,
        c.last_name
),

ranked_customers AS (
    SELECT
        *,
        NTILE(3) OVER (
            ORDER BY total_spent DESC, customer_id
        ) AS value_group
    FROM customer_value
)

SELECT
    customer_id,
    first_name,
    last_name,
    total_orders,
    total_items_purchased,
    total_spent,
    average_line_value,
    CASE
        WHEN value_group = 1 THEN 'Gold'
        WHEN value_group = 2 THEN 'Silver'
        ELSE 'Bronze'
    END AS customer_tier
FROM ranked_customers
ORDER BY total_spent DESC;


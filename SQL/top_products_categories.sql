
-- BUSINESS ANALYSIS 2: TOP 5 PRODUCTS WITHIN EACH CATEGORY
-- Purpose: Identify the five highest-revenue products in every category.

WITH product_revenue AS (
    SELECT
        p.product_id,
        p.product_name,
        p.category_id,
        p.category_name,
        SUM(f.quantity) AS units_sold,
        COUNT(DISTINCT f.order_id) AS total_orders,
        SUM(f.quantity * f.unit_price) AS gross_revenue
    FROM analytics.fact_sales AS f
    LEFT JOIN analytics.dim_products AS p
        ON f.product_id = p.product_id
    GROUP BY
        p.product_id,
        p.product_name,
        p.category_id,
        p.category_name
),

ranked_products AS (
    SELECT
        *,
        ROW_NUMBER() OVER (
            PARTITION BY category_id
            ORDER BY gross_revenue DESC
        ) AS category_rank
    FROM product_revenue
)

SELECT *
FROM ranked_products
WHERE category_rank <= 5
ORDER BY category_name, category_rank;


SELECT
    order_item_id AS sales_line_id,
    order_id,
    customer_id,
    product_id,
    category_id,
    order_date,
    order_status,
    product_name,
    sku,
    quantity,
    unit_price,
    discount_pct,
    cost_price

FROM {{ ref('int_order_items_enriched') }}

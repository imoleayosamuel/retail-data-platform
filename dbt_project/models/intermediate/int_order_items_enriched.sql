SELECT
    oi.order_item_id,
    oi.order_id,
    oi.product_id,
    oi.quantity,
    oi.unit_price,
    oi.discount_pct,
    o.customer_id,
    o.order_date,
    o.status AS order_status,
    p.product_name,
    p.sku,
    p.category_id,
    p.cost_price
FROM {{ ref('stg_order_items') }} AS oi
LEFT JOIN {{ ref('stg_orders') }} AS o
    ON oi.order_id = o.order_id
LEFT JOIN {{ ref('stg_products') }} AS p
    ON oi.product_id = p.product_id



-- BUSINESS ANALYSIS 4: PAYMENT SUCCESS RATE BY PAYMENT METHOD
-- Purpose: Analyse payment performance and success rates by method.

SELECT
    payment_method,
    COUNT(payment_id) AS total_transactions,

    COUNT(*) FILTER (
        WHERE LOWER(payment_status) = 'successful'
    ) AS successful_transactions,

    COUNT(*) FILTER (
        WHERE LOWER(payment_status) = 'failed'
    ) AS failed_transactions,

    COUNT(*) FILTER (
        WHERE LOWER(payment_status) = 'pending'
    ) AS pending_transactions,

    ROUND(
        (
            COUNT(*) FILTER (
                WHERE LOWER(payment_status) = 'successful'
            )::numeric
            / NULLIF(COUNT(payment_id), 0)
        ) * 100,
        2
    ) AS success_rate_percentage,

    SUM(amount) AS total_payment_amount,
    AVG(amount) AS average_payment_amount,
    COUNT(transaction_ref) AS transactions_with_reference,
    COUNT(paid_at) AS transactions_with_payment_date

FROM analytics.dim_payments

GROUP BY payment_method
ORDER BY success_rate_percentage DESC;


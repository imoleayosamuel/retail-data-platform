# Data quality notes (source: shop schema)

## Missing values

- addresses.postal_code: 465 of 465 missing (column is empty)

- customers.email: 15 of 310 missing

- customers.phone: 12 of 310 missing

- payments.transaction_ref: 85 of 1583 missing

- payments.paid_at: 302 of 1583 missing (check against payment_status)

- products.cost_price: 5 of 48 missing

## To check

- payments (1583) outnumber orders (1500): multiple payments per order?


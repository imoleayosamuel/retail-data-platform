# Data quality notes (source: shop schema)

## Missing values

* addresses.postal\_code: 465 of 465 missing (column is empty)
* customers.email: 15 of 310 missing
* customers.phone: 12 of 310 missing
* payments.transaction\_ref: 85 of 1583 missing
* payments.paid\_at: 302 of 1583 missing== explained, they are all failed failed(217) or pendind (85)payent, which is expected
* products.cost\_price: 5 of 48 missing

## To check

* payments (1583) outnumber orders (1500): multiple payments per order?
* &#x20;Inconsistent values(orders.status: "completed" written 3 ways: completed (822), Completed (69), COMPLETE (68))
* 


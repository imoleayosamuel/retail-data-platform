ONLINE RETAIL DATA PLATFORM

Business Performance & Analytical Insights Report

Reporting Period: January–December 2026
Reporting Cut-off: Early December 2026
Data Source: Online Retail Transactional Database
Analytical Environment: PostgreSQL Data Warehouse
Primary Analytical Dataset: "analytics.fact_sales"
Currency: United States Dollars (USD)

---

1. Executive Summary

This report presents a comprehensive analysis of commercial performance, product revenue, customer purchasing behaviour and payment outcomes across the Online Retail Data Platform for the 2026 reporting period.

The analysis was conducted using PostgreSQL analytical queries against structured transactional data stored in a dedicated data warehouse. Eight analytical areas were evaluated to identify revenue trends, purchasing patterns, product performance, customer value distribution and payment efficiency.

Key Business Findings

Revenue Performance

October recorded the strongest commercial performance, generating the highest monthly net revenue of $10,482,090 from 203 orders. March recorded the highest average order value (AOV) at $53,415.65. However, November experienced a 25.55% month-over-month revenue contraction, falling to $7,804,190. This decline coincided with a reduction in both order volume and average order value.

Product Performance

Smart Watch was the leading product by gross revenue, generating $5,180,000. Football recorded the highest unit volume among the selected top-five products, with 188 units sold. These findings demonstrate the distinction between revenue contribution and sales volume across product categories.

Customer Performance

Of the 310 customers in the warehouse, 309 had recorded purchasing activity. Customer spending was segmented into three equally sized groups using historical spending as the classification basis. Returning customer activity increased throughout most of the reporting period, reaching 106 customers in October. Conversely, monthly new-customer additions declined from their February peak of 57 to 11 in November.

Payment Performance

The warehouse contained 1,583 payment records, of which 1,222 were successful, representing an overall success rate of 77.20%. Pay on Delivery and Bank Transfer recorded the highest success rates at 79.55% and 79.37%, respectively. Wallet and USSD recorded the highest individual failure counts, with 47 failed transactions each.

Warehouse Reconciliation

A record-level investigation established that all 1,500 source orders were successfully loaded into the raw warehouse. Fifteen orders had no corresponding order-item records, while the remaining 1,485 orders were represented in "analytics.fact_sales". All 1,485 orders with order items were accounted for in the analytical fact table, with no unmatched orders identified.

Overall Assessment

The findings indicate that the platform experienced substantial revenue expansion through October, supported by increasing order activity and a growing proportion of returning customers. However, the November contraction, declining new-customer additions and payment failures represent areas requiring further investigation.

The reconciliation exercise also established that the difference between source order counts and analytical order counts reflects orders without associated order items, rather than missing records during warehouse loading or the exclusion of orders containing items.

The analysis provides a business performance baseline for monitoring commercial trends, improving customer acquisition and retention, and identifying opportunities to strengthen payment reliability.

---

2. Data Scope and Warehouse Reconciliation

2.1 Data Coverage

The analysis used seven source tables containing a combined 7,565 records. These tables supplied the transactional and dimensional data required for the analytical queries.

Source Table| Records| Analytical Role
Customers| 310| Customer identification and segmentation
Addresses| 465| Customer address information
Categories| 8| Product category classification
Products| 48| Product performance analysis
Orders| 1,500| Transaction and order-level information
Order Items| 3,651| Product quantities, prices and discounts
Payments| 1,583| Payment methods and transaction outcomes
Total| 7,565| 

2.2 Analytical Data Coverage

The analysis used the warehouse's "analytics.fact_sales" dataset for sales-related calculations, supported by relevant warehouse dimensions and payment records.

The following coverage was established:

- Customers: 310 records, including 309 customers with recorded purchasing activity.
- Products: 48 products distributed across eight categories.
- Orders: 1,500 source order records, of which 1,485 were represented in the monthly sales aggregations.
- Order Items: 3,651 transactional line-item records in the raw warehouse.
- Payments: 1,583 payment transaction records.
- Product Ranking: 40 records selected through the top-five-per-category analysis.

2.3 Reconciliation Findings

Warehouse reconciliation was performed to investigate the difference between the 1,500 source orders and the 1,485 distinct orders represented in the monthly sales aggregations.

Raw warehouse validation

All seven source tables were checked against their original record counts. The warehouse counts matched the source profiling results:

Source Table| Expected Records| Warehouse Records| Status
Customers| 310| 310| Match
Addresses| 465| 465| Match
Categories| 8| 8| Match
Products| 48| 48| Match
Orders| 1,500| 1,500| Match
Order Items| 3,651| 3,651| Match
Payments| 1,583| 1,583| Match
Total| 7,565| 7,565| Match

This confirmed that all source records were successfully loaded into the raw warehouse tables.

Order-to-order-item reconciliation

A record-level comparison was performed between "raw.orders" and "raw.order_items".

The investigation identified 15 orders without corresponding order-item records. These orders were retained in the raw warehouse but could not generate sales line-item records in "analytics.fact_sales".

Reconciliation Measure| Records
Total orders in "raw.orders"| 1,500
Orders with associated order items| 1,485
Orders without associated order items| 15
Orders represented in "analytics.fact_sales"| 1,485
Orders with items not represented in the fact table| 0

The 15 orders without order items were identified as:

"13, 113, 213, 313, 413, 513, 613, 713, 813, 913, 1013, 1113, 1213, 1313, 1413".

A further validation confirmed that all 1,485 orders with associated order items were represented in "analytics.fact_sales".

The difference between the source order count and the analytical order count therefore reflects the underlying order-to-order-item relationship. It was not caused by missing records during raw warehouse loading or by the omission of orders containing order items from the analytical fact table.

The investigation established the immediate reason these 15 orders do not appear in the sales fact table. It did not establish why the source system contains orders without associated order items.

Payment reconciliation

The Payments table contains 1,583 records, exceeding the 1,485 orders represented in monthly sales aggregations by 98 records.

This numerical difference does not independently establish a data quality problem because payment records and orders may have different relationship cardinalities. Multiple payment attempts, refunds or other payment-to-order relationships may contribute to the difference.

The payment-to-order relationship should therefore be assessed using payment and order identifiers before drawing conclusions about unmatched or additional payment records.

---

3. Revenue Performance Analysis

Business Question

How did monthly revenue evolve throughout 2026, and which periods experienced the strongest growth or contraction?

Analytical Methodology

Revenue performance was evaluated using transactional line-item data.

The analysis aggregated product quantities, unit prices and recorded discounts to calculate gross revenue, discount values and net revenue at the monthly level.

Common Table Expressions (CTEs) were used to organize the calculations, while PostgreSQL's "DATE_TRUNC()" function grouped transactions into monthly reporting periods.

The "LAG()" window function was applied to compare each month's net revenue against the preceding month and calculate month-over-month (MoM) changes.

For this report, net revenue represents sales value after the recorded line-item discounts, not operating profit.

Monthly Revenue Results

Month| Orders| Net Revenue ($)| MoM Change
January| 8| 334,675| —
February| 72| 3,677,005| +998.68%
March| 69| 3,685,680| +0.24%
April| 125| 6,670,675| +80.99%
May| 117| 5,591,905| -16.17%
June| 159| 7,417,230| +32.64%
July| 173| 8,409,940| +13.38%
August| 193| 9,216,510| +9.59%
September| 184| 9,064,310| -1.65%
October| 203| 10,482,090| +15.64%
November| 176| 7,804,190| -25.55%
December*| 6| 187,115| -97.60%

December contains partial-month records and is excluded from full-month performance comparisons.

Business Insights

Revenue expansion

Revenue increased substantially between January and October, rising from $334,675 to $10,482,090.

The most significant monthly expansion occurred in February (+998.68%), April (+80.99%) and June (+32.64%). October subsequently established the highest recorded monthly revenue.

Periods of contraction

Three full-month contractions were observed:

- May: -16.17%.
- September: -1.65%.
- November: -25.55%.

November represents the most significant contraction among the completed reporting months.

December reporting consideration

December recorded $187,115 across six orders at the reporting cut-off. This represents incomplete monthly activity and should not be interpreted as evidence of a full-month decline in commercial performance.

Business Implication

The October performance provides a reference point for the platform's strongest observed revenue month. The November contraction warrants further investigation into order volume, average order value, product mix and discount activity.

---

4. Monthly Order Volume and Average Order Value

Business Question

How did monthly purchasing activity and average customer spending per order contribute to revenue performance?

Analytical Methodology

The analysis first aggregated discounted line-item values at the individual order level.

These order-level totals were subsequently grouped by month to calculate:

- Total orders represented in the sales dataset.
- Monthly revenue.
- Average order value.

Average order value was calculated as:

AOV = Total Monthly Revenue / Number of Orders

This approach ensures that the average is calculated using order-level spending rather than individual product line items.

Monthly Results

Month| Total Orders| Revenue ($)| Average Order Value ($)
January| 8| 334,675| 41,834.38
February| 72| 3,677,005| 51,069.51
March| 69| 3,685,680| 53,415.65
April| 125| 6,670,675| 53,365.40
May| 117| 5,591,905| 47,794.06
June| 159| 7,417,230| 46,649.25
July| 173| 8,409,940| 48,612.37
August| 193| 9,216,510| 47,753.94
September| 184| 9,064,310| 49,262.55
October| 203| 10,482,090| 51,635.91
November| 176| 7,804,190| 44,341.99
December*| 6| 187,115| 31,185.83

December is incomplete.

Business Insights

Order volume growth

Order volume increased considerably from eight orders in January to 203 in October, indicating substantial growth in recorded purchasing activity.

October also achieved the highest monthly order volume in the reporting period.

Average order value performance

March recorded the highest AOV at $53,415.65, despite having only 69 orders. This demonstrates that the highest revenue month does not necessarily have the highest average spending per order.

October combined a high order count with a relatively strong AOV, contributing to its leading revenue position.

November performance decline

Between October and November:

Performance Indicator| October| November| Change
Orders| 203| 176| -13.30%
Revenue| $10,482,090| $7,804,190| -25.55%
AOV| $51,635.91| $44,341.99| -14.13%

The November revenue reduction of $2,677,900 reflects two simultaneous changes: fewer orders and lower average spending per order.

The combination indicates that the decline was not exclusively associated with reduced transaction volume. The average value of individual orders also decreased.

Business Implication

Order volume and average order value should be monitored together when evaluating commercial performance. Improving transaction frequency alone may not be sufficient to sustain revenue growth if average spending per order continues to decline.

Further analysis of product mix, discounts and order quantities would help identify the underlying drivers of the November contraction.

---

5. Product Performance Analysis by Category

Business Question

Which products contribute the highest gross revenue within each category, and how does revenue performance compare with unit sales volume?

Analytical Methodology

Product performance was evaluated by aggregating quantities sold and unit prices to calculate gross revenue.

Products were ranked independently within each category using:

"ROW_NUMBER() OVER (PARTITION BY category_id ORDER BY gross_revenue DESC)"

The resulting ranking was filtered to retain the five highest-ranked products within each category.

This produced 40 product records across eight categories.

The analysis considered two performance dimensions:

- Gross revenue contribution.
- Units sold.

Gross revenue reflects sales value before discounts and should not be interpreted as product profit.

Category Leaders

Category| Leading Product| Gross Revenue ($)
Electronics| Smart Watch| 5,180,000
Home & Kitchen| Blender| 4,284,000
Fashion| Canvas Sneakers| 2,919,000
Sports & Outdoors| Dumbbell Set| 2,718,000
Toys & Games| Doll House| 2,497,500
Beauty & Personal Care| Electric Shaver| 2,214,000
Groceries| Tomato Paste Carton| 1,788,000
Books & Stationery| Paperback Novel| 755,000

Business Insights

Category revenue leadership

Electronics recorded the strongest category-leading product revenue, with Smart Watch generating $5,180,000.

Home & Kitchen followed with Blender generating $4,284,000. Dinner Set also performed strongly, ranking second within its category at $3,762,000.

These results identify Electronics and Home & Kitchen as important areas of product revenue contribution within the evaluated top-five selections.

Revenue versus unit volume

Football recorded the highest unit sales among the selected top-five products, with 188 units sold.

However, its unit volume did not translate into the highest gross revenue.

This highlights an important distinction in product performance: products with higher selling prices may generate greater revenue with fewer units sold, while lower-priced products may achieve higher sales volumes.

Business Implication

Product performance should not be evaluated using revenue or unit volume in isolation.

The business should consider both measures when making inventory, pricing and product promotion decisions. Products with strong unit movement may support transaction frequency, while high-revenue products may contribute more significantly to total sales value.

---

6. Customer Spend Segmentation

Business Question

How is historical customer spending distributed across active purchasing customers?

Analytical Methodology

Total customer spending was aggregated for the 309 customers with recorded purchasing activity.

The customers were subsequently divided into three equally sized groups using PostgreSQL's "NTILE(3)" window function, ordered by total spending in descending order.

The resulting groups were classified as:

- Gold: Highest-spending customers.
- Silver: Mid-level spending customers.
- Bronze: Lowest-spending customers.

Each group contains 103 customers.

This analysis represents historical spending segmentation within the available dataset. It serves as a customer lifetime value proxy rather than a predictive measurement of future customer lifetime value.

Segmentation Results

Customer Tier| Customers| Minimum Spend ($)| Maximum Spend ($)
Gold| 103| 295,400| 803,000
Silver| 103| 171,400| 294,800
Bronze| 103| 8,500| 166,500
Total| 309| —| —

Business Insights

Customer spending distribution

The three customer groups contain equal numbers of purchasing customers, but their spending ranges differ considerably.

Gold customers represent the highest-spending segment, with individual recorded spending ranging from $295,400 to $803,000.

Bronze customers have the lowest recorded spending, with values ranging from $8,500 to $166,500.

Segmentation considerations

The use of "NTILE(3)" creates relative customer segments based on the distribution of spending in the available dataset.

Consequently, tier membership is not determined by permanent spending thresholds. The classification may change as additional transactions are recorded and the customer population evolves.

Business Implication

The segmentation provides a foundation for differentiated customer engagement.

Potential applications include loyalty initiatives for high-spending customers, repeat-purchase campaigns for mid-tier customers and targeted re-engagement activities for lower-spending customers.

Future iterations could incorporate purchase frequency, recency and customer profitability to provide a more comprehensive customer value model.

---

7. Payment Performance Analysis

Business Question

What is the overall payment success rate, and how does transaction performance differ across payment methods?

Analytical Methodology

Payment transactions were grouped by payment method and transaction status.

Conditional aggregation using PostgreSQL's "FILTER (WHERE status = ...)" clause was applied to calculate successful, failed, pending and refunded transaction counts.

Payment success rate was calculated as:

Payment Success Rate = Successful Transactions / Total Transactions × 100

The analysis covered all 1,583 payment records in the warehouse.

7.1 Overall Payment Status

Payment Status| Transactions| Share of Total
Successful| 1,222| 77.20%
Failed| 217| 13.71%
Pending| 85| 5.37%
Refunded| 59| 3.73%
Total| 1,583| 100.00%

7.2 Payment Performance by Method

Payment Method| Total Txns| Successful| Failed| Pending| Refunded| Success Rate
Pay on Delivery| 313| 249| 39| 19| 6| 79.55%
Bank Transfer| 349| 277| 39| 15| 18| 79.37%
Wallet| 307| 233| 47| 14| 13| 75.90%
USSD| 327| 247| 47| 18| 15| 75.54%
Card| 287| 216| 45| 19| 7| 75.26%
Total| 1,583| 1,222| 217| 85| 59| 77.20%

Business Insights

Overall payment efficiency

The overall payment success rate was 77.20%, meaning approximately three out of every four recorded payment transactions were successful.

Failed transactions accounted for 13.71% of all payment records, while pending and refunded transactions accounted for 5.37% and 3.73%, respectively.

Payment method comparison

Pay on Delivery recorded the highest success rate at 79.55%, closely followed by Bank Transfer at 79.37%.

Card recorded the lowest success rate at 75.26%, followed by USSD at 75.54% and Wallet at 75.90%.

The difference between the highest and lowest payment method success rates was approximately 4.29 percentage points.

Transaction failure patterns

Wallet and USSD recorded the highest failure counts, with 47 failed transactions each.

Card and Pay on Delivery recorded the highest pending transaction counts, with 19 each.

Bank Transfer recorded the highest refund count, with 18 transactions.

These patterns identify areas requiring further investigation, although transaction counts alone do not establish the underlying causes of payment failures or refunds.

Business Implication

Payment performance should be monitored at the individual payment-method level rather than relying exclusively on an overall success rate.

The business should investigate payment failure reasons, pending transaction resolution and refund patterns to identify operational weaknesses and opportunities to improve payment completion.

---

8. New and Returning Customer Activity

Business Question

How does monthly customer activity divide between first-time purchasers and customers who have purchased previously?

Analytical Methodology

Customer purchasing activity was evaluated by identifying each customer's first recorded purchase month.

The first purchase month was determined using:

"MIN(DATE_TRUNC('month', order_date))"

Each customer's subsequent monthly activity was compared against this first purchase month.

Customers making their first recorded purchase during a reporting month were classified as New Customers. Customers with purchasing activity in a month after their first recorded purchase month were classified as Returning Customers.

The analysis measured monthly active customers, new customers, returning customers and the proportion of active customers classified as returning.

Monthly Customer Activity

Month| Active Customers| New Customers| Returning Customers| Returning Share
January| 8| 8| 0| 0.0%
February| 60| 57| 3| 5.0%
March| 52| 39| 13| 25.0%
April| 81| 39| 42| 51.9%
May| 86| 33| 53| 61.6%
June| 104| 28| 76| 73.1%
July| 106| 31| 75| 70.8%
August| 127| 26| 101| 79.5%
September| 116| 20| 96| 82.8%
October| 123| 17| 106| 86.2%
November| 102| 11| 91| 89.2%
December*| 6| 0| 6| 100.0%

December is incomplete.

Business Insights

Growth in returning customer activity

Returning customer activity increased substantially throughout the reporting period.

Returning customers first became the majority of monthly active customers in April, representing 51.9% of active customers.

Their share subsequently exceeded 70% from June through November, reaching its highest reported level of 89.2% in November.

October recorded the highest absolute number of returning customers, with 106.

Declining new-customer additions

New-customer activity peaked in February at 57 customers.

Thereafter, monthly new-customer additions generally declined, reaching 11 in November.

This trend suggests that customer acquisition deserves further investigation, particularly in comparison with the increasing contribution of returning customers.

Customer activity interpretation

Monthly active customer counts represent distinct purchasing customers within each month.

They should not be summed across months to estimate annual unique customers because the same customer may appear in multiple reporting periods.

Business Implication

The platform demonstrates an increasing contribution from previously acquired customers.

This provides a useful foundation for customer retention and loyalty initiatives. However, declining new-customer additions may affect future customer-base expansion if acquisition activity does not improve.

A balanced strategy should therefore address both customer retention and new-customer acquisition.

---

9. Limitations and Recommended Actions

9.1 Analytical Limitations

The findings should be interpreted within the boundaries of the available dataset and reporting period.

Incomplete December reporting

December contains only partial-month records as of the reporting cut-off. Its revenue and order volume are therefore not directly comparable with completed months.

Orders without associated order items

The raw warehouse contains 1,500 orders, of which 15 have no corresponding order-item records. These orders remain preserved in "raw.orders" but do not appear in the order-item-level sales fact table.

The remaining 1,485 orders with associated order items were all accounted for in "analytics.fact_sales". The investigation established the immediate reason for their absence from the sales analysis but did not determine why the source system contains orders without associated items.

Payment-to-order relationship

The Payments table contains 1,583 records, exceeding the 1,485 orders represented in monthly sales aggregations. The exact relationship between these records and individual orders requires further validation. The difference should not be interpreted as 98 missing or unmatched transactions without examining payment and order identifiers.

Incomplete cost and operational data

The available analysis primarily measures revenue and transaction performance. Complete product cost and operating expense information was not established for this report. Consequently, revenue figures cannot be used to determine net profit or product profitability.

Missing source attributes

Source profiling identified missing values in selected fields, including customer contact information, product cost prices and payment details. Their impact depends on the specific analytical fields and transformations involved.

Payment failure diagnosis

The payment analysis identifies transaction outcomes but does not establish the underlying causes of failed, pending or refunded transactions. Additional payment gateway response codes and transaction-level diagnostic information would be required.

Historical customer value

Customer segmentation is based on observed spending within the available dataset. It does not incorporate predictive customer lifetime value, acquisition costs, retention probabilities or future purchasing behaviour.

9.2 Recommended Business and Technical Actions

1. Investigate orders without associated items

Review the 15 orders identified without corresponding order-item records to establish why they exist in the source data.

Examine their order statuses, creation process and relevant source-system relationships. Preserve the original records unless a verified business rule supports a correction.

2. Complete payment-to-order reconciliation

Investigate the relationship between the 1,583 payment records and the orders represented in the sales analysis.

Compare source and warehouse records using order identifiers, payment identifiers, transaction statuses and relevant date fields. Establish whether multiple payment attempts, refunds or other transaction relationships explain the numerical difference.

3. Investigate November's revenue contraction

Conduct a comparative analysis of October and November across:

- Product and category revenue.
- Order quantities.
- Discount distribution.
- Average order value.
- New and returning customer contributions.

This will help establish which factors contributed most significantly to the observed revenue decline.

4. Improve payment transaction monitoring

Investigate the failure patterns associated with Wallet and USSD, pending transactions across Card and Pay on Delivery, and the comparatively high refund count recorded for Bank Transfer.

Introduce monitoring of payment status transitions and transaction failure reasons where the required source information is available.

5. Strengthen customer acquisition and retention

Develop customer engagement strategies around the existing spending segments.

Prioritize retention initiatives for high-spending customers while evaluating acquisition channels and campaigns responsible for bringing new customers onto the platform.

6. Expand customer value measurement

Extend the existing customer analysis beyond historical spending by incorporating purchase recency, transaction frequency, customer retention and, where available, acquisition and service costs.

This would provide a stronger foundation for customer lifetime value estimation and customer profitability analysis.

7. Improve analytical reporting and monitoring

Use the existing warehouse and SQL analytical outputs as the foundation for a business intelligence reporting layer.

Recommended monitoring indicators include:

- Monthly revenue and growth rate.
- Order volume and average order value.
- Product and category revenue contribution.
- Customer acquisition and returning customer share.
- Payment success and failure rates.
- Customer spending distribution.

These measures would support consistent performance monitoring and more timely identification of business changes.

---

10. Conclusion

The Online Retail Data Platform analysis demonstrates how structured transactional data can be transformed into meaningful business intelligence through data warehousing and analytical SQL.

The findings reveal substantial revenue expansion through October, increasing order activity, strong contributions from selected product categories and a growing proportion of returning customers.

At the same time, the November revenue contraction, declining new-customer additions and payment transaction failures highlight areas requiring further business investigation.

The warehouse reconciliation exercise confirmed that all 7,565 source records were successfully loaded into the raw warehouse tables. It also established that 15 of the 1,500 source orders had no associated order-item records, while all 1,485 orders with order items were represented in "analytics.fact_sales".

This distinction explains the difference between total source orders and orders included in the monthly sales analysis. It provides evidence that the observed order-count difference is associated with the source data's order-to-order-item relationship rather than missing records during warehouse loading or the omission of orders containing items from the analytical fact table.

The payment-to-order relationship remains an area for further validation, as payment records and orders may have different relationship cardinalities.

Overall, the data warehouse provides a foundation for evaluating commercial performance and customer behaviour. Further improvements in payment reconciliation, transaction monitoring, customer value measurement and business intelligence reporting would strengthen its usefulness as a decision-support platform.

The principal outcome is a structured analytical foundation that converts transactional records into measurable business insights and provides clear directions for further operational and commercial improvement.


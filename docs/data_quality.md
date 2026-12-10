Data Quality Report

1. Overview

Data quality assessment was performed on the seven source tables extracted from the online retail PostgreSQL database.

The purpose was to identify missing values, duplicate records, completeness issues and potential relationship inconsistencies before and during the loading and transformation process.

2. Source Data Summary

Source Table| Records
Customers| 310
Addresses| 465
Categories| 8
Products| 48
Orders| 1,500
Order Items| 3,651
Payments| 1,583
Total| 7,565

All seven source tables were successfully extracted and loaded into the warehouse. The warehouse record counts were verified against the source counts.

3. Identified Data Quality Issues

3.1 Missing Values

The profiling exercise identified missing values in the payments table:

Column| Missing Records
transaction_ref| 85
paid_at| 302

These missing values were retained as source data characteristics. No unsupported values were invented to fill the gaps.

3.2 Duplicate Records

Duplicate checks were performed during profiling.

The customers table had zero duplicate records based on the customer ID check. The payments table also had zero duplicate records based on the payment ID check.

3.3 Orders Without Order Items

Warehouse reconciliation identified 15 orders without corresponding records in the order_items table.

The affected order IDs were:

13, 113, 213, 313, 413, 513, 613, 713, 813, 913, 1013, 1113, 1213, 1313 and 1413.

The reconciliation established that:

- Total source orders: 1,500.
- Orders with associated order items: 1,485.
- Orders without associated order items: 15.
- Orders with order items missing from the analytical fact table: 0.

The analytical fact table operates at order-item grain. Consequently, orders without associated order items cannot generate corresponding sales fact records.

These 15 records remain available in the raw warehouse layer. Their absence from the sales fact table is a consequence of the available source relationships, not a failed extraction or loading operation.

4. Data Quality Handling

The following measures were applied during the project:

1. Source record counts were compared with warehouse record counts to verify extraction and loading completeness.
2. Duplicate checks were performed to identify repeated records.
3. Missing payment values were documented rather than replaced with fabricated information.
4. Orders without associated order items were identified through reconciliation queries.
5. Raw source records were retained in the warehouse to preserve the original data.
6. Analytical results were interpreted according to the defined grain of the fact table.

5. Conclusion

The profiling and reconciliation exercises provided visibility into missing values, duplicate records and source relationship inconsistencies.

All seven source tables were successfully loaded into the warehouse, with their record counts matching the source database.

The 15 orders without associated order items were accounted for during reconciliation, and all 1,485 orders containing order items were represented in the analytical fact table.

These findings provide a documented basis for interpreting the analytical results and understanding the limitations of the available source data.

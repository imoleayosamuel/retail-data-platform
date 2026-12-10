# Data Profiling Findings

## 1. Overview

Data profiling was performed on the seven source tables extracted from the online retail database.

The purpose was to examine data completeness, consistency, duplicate records, and potential relationship issues before loading and transforming the data.

## 2. Source Data Summary

| Source Table | Number of Records |
|---|---:|
| Customers | 310 |
| Addresses | 465 |
| Categories | 8 |
| Products | 48 |
| Orders | 1,500 |
| Order Items | 3,651 |
| Payments | 1,583 |
| **Total** | **7,565** |

## 3. Data Quality Findings

### Missing Values

| Table | Column | Missing Values |
|---|---|---:|
| Customers | Email | 15 |
| Customers | Phone | 12 |
| Addresses | Postal Code | 465 |
| Products | Cost Price | 5 |
| Payments | Transaction Reference | 85 |
| Payments | Paid At | 302 |

### Duplicate Records

No fully duplicated rows were identified during the profiling checks.

### Relationship Checks

No unmatched product-category relationships were observed during the profiling exercise.

## 4. Observations

- All 465 address records had missing postal codes.
- Some customer contact information was incomplete.
- A small number of products had missing cost prices.
- Some payment records lacked transaction references and payment timestamps.
- No fully duplicated records were identified.

## 5. Recommendations

1. Investigate missing customer contact information before using it for customer communication.
2. Review missing product cost prices before performing profitability analysis.
3. Treat missing payment timestamps and transaction references carefully in payment analysis.
4. Preserve missing values where the original information cannot be reliably recovered.
5. Include appropriate data quality tests in the transformation workflow.

## 6. Conclusion

The profiling exercise identified missing values in selected columns but did not identify fully duplicated rows or unmatched product-category relationships.

These findings informed the subsequent data loading, transformation, and analytical stages of the Online Retail Data Platform.

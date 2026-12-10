
# Online Retail Data Platform — Data Lineage

## 1. Overview

This document describes how data flows through the Online Retail Data Platform, from the source database to the analytical warehouse.

## 2. Data Sources

The source database is hosted on Supabase PostgreSQL.

The platform extracts seven tables from the `shop` schema:

- customers
- addresses
- categories
- products
- orders
- order_items
- payments

## 3. Data Flow

The data pipeline follows this sequence:

1. **Source:** Data originates from the Supabase PostgreSQL database.
2. **Extraction:** Python scripts extract the seven source tables.
3. **Raw storage:** Extracted records are saved as CSV files in `data/raw/`.
4. **Loading:** Python and SQLAlchemy load the CSV data into the warehouse PostgreSQL `raw` schema.
5. **Incremental loading:** Python checks source update timestamps and loads changed records.
6. **Staging:** dbt staging models expose the raw tables for transformation.
7. **Intermediate transformation:** dbt joins and enriches order-item data.
8. **Marts:** dbt produces fact and dimension models for business analysis.

## 4. Transformation Models

### Staging
- stg_customers
- stg_addresses
- stg_categories
- stg_products
- stg_orders
- stg_order_items
- stg_payments

### Intermediate
- int_order_items_enriched

### Marts
- Fact_sales
- Dim_customers
- Dim_products
- Dim_payments

## 5. Data Lineage Diagram

```text
Supabase PostgreSQL
    |
    | Python Extraction
    v
CSV Files (data/raw/)
    |
    | Python / SQLAlchemy Loading
    v
Warehouse PostgreSQL (raw schema)
    |
    | dbt Staging
    v
Staging Models
    |
    | dbt Transformation
    v
Intermediate Model
(int_order_items_enriched)
    |
    | dbt Marts
    v
Fact and Dimension Models
    |
    v
Business SQL Analytics
```

## 6. Pipeline Orchestration

The pipeline is coordinated through:

`src/Orchestration/run_pipeline.py`

The orchestrator supports incremental loading and dbt transformations. Initial extraction and raw loading can be triggered using the `--initial-load` option.

## 7. Analytical Outputs

The final models support:

- Revenue analysis over time.
- Product and category performance.
- Customer value analysis.
- Monthly order volume and average order value.
- Payment pattern analysis.

## 8. Conclusion

The data lineage provides traceability from the source database to the analytical warehouse, supporting data quality, reproducibility and business reporting.


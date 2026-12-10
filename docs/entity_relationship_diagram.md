
# Online Retail Data Platform — Entity Relationship Diagram (ERD)

## 1. Overview

This document describes the logical relationships between the seven source entities used in the Online Retail Data Platform.

The ERD identifies primary keys, foreign keys and the relationships that support sales and business analysis.

## 2. Entities and Primary Keys

| Entity | Primary Key |
|---|---|
| customers | customer_id |
| addresses | address_id |
| categories | category_id |
| products | product_id |
| orders | order_id |
| order_items | order_item_id |
| payments | payment_id |

## 3. Entity Relationships

The following relationships are used by the transformation models:

1. Customers to Orders: `customer_id`
2. Orders to Order Items: `order_id`
3. Products to Order Items: `product_id`
4. Categories to Products: `category_id`
5. Orders to Payments: `order_id`

The addresses entity is included in the source dataset. Its relationship to customers should be confirmed against the actual source schema before defining its foreign key.

## 4. ERD Diagram

```mermaid
erDiagram
    CUSTOMERS ||--o{ ORDERS : places
    ORDERS ||--o{ ORDER_ITEMS : contains
    PRODUCTS ||--o{ ORDER_ITEMS : appears_in
    CATEGORIES ||--o{ PRODUCTS : classifies
    ORDERS ||--o{ PAYMENTS : receives

    CUSTOMERS {
        bigint customer_id PK
    }

    ADDRESSES {
        bigint address_id PK
    }

    CATEGORIES {
        bigint category_id PK
    }

    PRODUCTS {
        bigint product_id PK
        bigint category_id FK
    }

    ORDERS {
        bigint order_id PK
        bigint customer_id FK
    }

    ORDER_ITEMS {
        bigint order_item_id PK
        bigint order_id FK
        bigint product_id FK
    }

    PAYMENTS {
        bigint payment_id PK
        bigint order_id FK
    }
```

## 5. Relationship Explanation

- A customer can place multiple orders.
- An order can contain multiple order items.
- A product can appear in multiple order items.
- A category can classify multiple products.
- An order can have multiple payment records.

These relationships form the foundation of the sales fact model and the customer, product and payment dimensions.

## 6. Warehouse Model

The analytical warehouse contains:

### Fact Table
- Fact_sales

### Dimension Tables
- Dim_customers
- Dim_products
- Dim_payments

The fact table stores sales-line information, while the dimension tables provide descriptive information for analytical reporting.

## 7. Conclusion

The ERD provides a logical view of the retail data structure and supports the design of the warehouse, dbt transformations and business intelligence queries.

**Note:** The diagram represents logical relationships used by the pipeline. It does not claim that all corresponding foreign-key constraints have been physically enforced in PostgreSQL.


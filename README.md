Online Retail Data Platform

1. Project Overview

The Online Retail Data Platform is an end-to-end data engineering project designed to extract, load, transform, and analyse retail transaction data.

The project implements a data pipeline that retrieves data from a PostgreSQL source database, extracts it into CSV files, loads it into a separate PostgreSQL data warehouse, and transforms it using dbt.

The resulting analytical data models support business reporting and decision-making through SQL-based analysis.

2. Project Objectives

The main objectives are to:

- Build an end-to-end data engineering pipeline.
- Extract data from a relational source database.
- Implement raw data loading and incremental loading.
- Design a structured data warehouse.
- Transform raw data using dbt.
- Develop fact and dimension models.
- Perform data profiling and quality checks.
- Produce business-oriented SQL analytical queries.
- Implement pipeline orchestration and logging.

3. Project Architecture

The platform follows this workflow:

PostgreSQL Source Database
          |
          v
   Python Extraction
          |
          v
     Raw CSV Files
          |
          v
PostgreSQL Data Warehouse
          |
          v
       Raw Schema
          |
          v
      dbt Staging
          |
          v
   Intermediate Models
          |
          v
       Data Marts
          |
          v
 Fact and Dimension Models
          |
          v
   Business SQL Analytics

4. Technologies Used

Technology| Purpose
Python| Data extraction, loading and orchestration
PostgreSQL| Source database and data warehouse
SQL| Data querying and business analytics
dbt Core| Data transformation and testing
pandas| Data processing and CSV handling
SQLAlchemy| Database connectivity
psycopg2| PostgreSQL connectivity
python-dotenv| Environment variable management
Git and GitHub| Version control and project management
Visual Studio Code| Development environment

5. Source Data

The source database contains seven tables:

Table| Description
customers| Customer information
addresses| Customer address records
categories| Product categories
products| Product information
orders| Customer order records
order_items| Individual items within orders
payments| Payment transactions

The previously recorded source dataset contains 7,565 rows across the seven tables.

6. Data Engineering Pipeline

6.1 Data Extraction

Python scripts connect to the source PostgreSQL database and extract the seven source tables into CSV files.

6.2 Data Loading

The extracted data is loaded into a separate PostgreSQL data warehouse under a raw schema.

The project also implements incremental loading using source timestamps and conflict-handling logic to support updates without unnecessarily duplicating existing records.

6.3 Data Transformation

dbt is used to organise transformations into three layers:

- Staging: Initial models representing the individual source tables.
- Intermediate: Enriched and joined datasets used by downstream models.
- Marts: Analytical fact and dimension models.

6.4 Data Warehouse Models

The analytical layer includes:

Fact table

- Fact_sales

Dimension tables

- Dim_customers
- Dim_products
- Dim_payments

These models support analysis of sales, customers, products, and payment activities.

7. Data Quality and Profiling

Data profiling was performed to identify missing values, duplicate records, and potential relationship issues.

Key findings included:

- Missing customer email and phone values.
- Missing postal codes in address records.
- Missing cost prices in some product records.
- Missing transaction references and payment timestamps.
- No fully duplicated rows identified during profiling.
- No unmatched product-category relationships observed during the profiling exercise.

Detailed findings are documented in:

"docs/data_profiling_findings.md"

8. Business Analytics

Five SQL analytical queries were developed:

SQL File| Analytical Purpose
revenue_over_time.sql| Analyse revenue trends over time
top_products_categories.sql| Identify top-performing products and categories
valuable_customers.sql| Identify valuable customers
monthly_orders_aov.sql| Analyse monthly orders and average order value
payment_patterns.sql| Examine payment methods and payment statuses

These queries are designed to support retail business intelligence and decision-making.

9. Pipeline Orchestration and Logging

A Python orchestration script coordinates the pipeline execution.

The orchestrator supports:

- Initial data extraction and raw loading.
- Incremental data loading.
- dbt transformation execution.
- Pipeline error handling.
- Execution logging.

Pipeline logs are written to the project's "logs/" directory.

10. Project Structure

Online-Retail-Data-Platform/
│
├── data/
│   └── raw/
│
├── dbt_project/
│   ├── models/
│   │   ├── staging/
│   │   ├── intermediate/
│   │   └── marts/
│   ├── tests/
│   └── dbt_project.yml
│
├── docs/
│   ├── data_profiling_findings.md
│   ├── data_lineage.md
│   └── entity_relationship_diagram.md
│
├── logs/
│
├── notebooks/
│
├── SQL/
│   ├── revenue_over_time.sql
│   ├── top_products_categories.sql
│   ├── valuable_customers.sql
│   ├── monthly_orders_aov.sql
│   └── payment_patterns.sql
│
├── src/
│   ├── Extraction/
│   ├── Loading/
│   └── Orchestration/
│
├── tests/
│
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt

11. Setup and Execution

Prerequisites

- Python
- PostgreSQL
- dbt Core
- Git
- Visual Studio Code

Environment Configuration

Clone the repository:

git clone <your-repository-url>

Navigate into the project directory:

cd Online-Retail-Data-Platform

Create and activate a Python virtual environment.

Install project dependencies:

pip install -r requirements.txt

Configure the required database credentials in a local ".env" file using ".env.example" as a guide.

Configure the dbt PostgreSQL connection in the local dbt profiles file.

Run the Pipeline

For incremental loading and dbt transformations:

python src/Orchestration/run_pipeline.py

For initial extraction and raw data loading:

python src/Orchestration/run_pipeline.py --initial-load

Important: The initial-load process replaces existing raw warehouse tables. Use it carefully.

12. Documentation

Additional project documentation:

- "docs/data_profiling_findings.md" — Data quality and profiling findings.
- "docs/data_lineage.md" — Data flow from source to analytical models.
- "docs/entity_relationship_diagram.md" — Logical entity relationships.

13. Project Outcomes

The project demonstrates practical implementation of:

- Relational database extraction.
- ETL/ELT pipeline development.
- Data warehouse loading.
- Incremental data processing.
- SQL-based data transformation.
- Dimensional data modelling.
- Data quality assessment.
- Pipeline orchestration.
- Business-oriented analytical querying.

14. Conclusion

The Online Retail Data Platform demonstrates an end-to-end data engineering workflow, from source data extraction to analytical data modelling.

It provides a foundation for retail reporting, business intelligence, and future extensions involving dashboard development, automated scheduling, cloud data infrastructure, and advanced analytics.

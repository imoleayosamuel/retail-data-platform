import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

tables = [
    "customers",
    "addresses",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments"
]

conn = psycopg2.connect(
    host=os.getenv("WAREHOUSE_DB_HOST"),
    port=os.getenv("WAREHOUSE_DB_PORT"),
    dbname=os.getenv("WAREHOUSE_DB_NAME"),
    user=os.getenv("WAREHOUSE_DB_USER"),
    password=os.getenv("WAREHOUSE_DB_PASSWORD")
)

try:
    with conn.cursor() as cursor:
        total = 0

        for table in tables:
            cursor.execute(f'SELECT COUNT(*) FROM raw."{table}"')
            count = cursor.fetchone()[0]
            total += count
            print(f"{table}: {count:,} records")

        print(f"\nTOTAL: {total:,} records")

finally:
    conn.close()

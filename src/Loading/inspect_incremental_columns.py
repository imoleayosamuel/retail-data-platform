
import os
import psycopg2
from pathlib import Path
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
    "payments",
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
        for table in tables:
            cursor.execute(f"""
                SELECT
                    COUNT(*),
                    COUNT(updated_at),
                    COUNT(*) - COUNT(updated_at),
                    MIN(updated_at),
                    MAX(updated_at)
                FROM raw."{table}"
            """)

            result = cursor.fetchone()

            print(f"\n--- {table} ---")
            print(f"Total rows: {result[0]}")
            print(f"Non-null updated_at: {result[1]}")
            print(f"Null updated_at: {result[2]}")
            print(f"Earliest update: {result[3]}")
            print(f"Latest update: {result[4]}")

finally:
    conn.close()



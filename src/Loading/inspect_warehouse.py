import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

conn = psycopg2.connect(
    host=os.getenv("WAREHOUSE_DB_HOST"),
    port=os.getenv("WAREHOUSE_DB_PORT"),
    dbname=os.getenv("WAREHOUSE_DB_NAME"),
    user=os.getenv("WAREHOUSE_DB_USER"),
    password=os.getenv("WAREHOUSE_DB_PASSWORD"),
)

try:
    with conn.cursor() as cursor:
        cursor.execute("""
            SELECT table_name, column_name, data_type, is_nullable
            FROM information_schema.columns
            WHERE table_schema = 'raw'
            ORDER BY table_name, ordinal_position;
        """)

        rows = cursor.fetchall()

    current_table = None

    for table, column, data_type, nullable in rows:
        if table != current_table:
            current_table = table
            print(f"\n{table}")
            print("-" * len(table))

        print(f"  {column}: {data_type} | nullable={nullable}")

finally:
    conn.close()

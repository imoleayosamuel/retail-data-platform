import psycopg2
import os
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

conn = psycopg2.connect(
    host=os.getenv("WAREHOUSE_DB_HOST"),
    port=os.getenv("WAREHOUSE_DB_PORT"),
    dbname=os.getenv("WAREHOUSE_DB_NAME"),
    user=os.getenv("WAREHOUSE_DB_USER"),
    password=os.getenv("WAREHOUSE_DB_PASSWORD")
)

try:
    with conn.cursor() as cursor:
        cursor.execute("""
            SELECT table_name, data_type
            FROM information_schema.columns
            WHERE table_schema = 'raw'
              AND column_name = 'updated_at'
            ORDER BY table_name;
        """)

        for table, data_type in cursor.fetchall():
            print(f"{table}: {data_type}")
finally:
    conn.close()

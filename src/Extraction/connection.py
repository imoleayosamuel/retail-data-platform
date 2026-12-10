import os
from pathlib import Path
from dotenv import load_dotenv
import psycopg2

# Load environment variables
env_path = Path(__file__).resolve().parents[2] / ".env"
load_dotenv(dotenv_path=env_path, override=True)

# Database configuration
config = {
    "host": os.getenv("SOURCE_DB_HOST"),
    "port": os.getenv("SOURCE_DB_PORT"),
    "dbname": os.getenv("SOURCE_DB_NAME"),
    "user": os.getenv("SOURCE_DB_USER"),
    "password": os.getenv("SOURCE_DB_PASSWORD"),
    "sslmode": "require",
}

tables = [
    "customers",
    "addresses",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments"
]

conn = None

try:
    conn = psycopg2.connect(**config)

    print("\nSUPABASE CONNECTION SUCCESSFUL")
    print("-" * 40)

    with conn.cursor() as cur:
        for table in tables:
            cur.execute(f'SELECT COUNT(*) FROM shop."{table}"')
            count = cur.fetchone()[0]
            print(f"{table}: {count:,} records")

except Exception as error:
    print("Error:", error)

finally:
    if conn:
        conn.close()

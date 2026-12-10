import os
import csv
from pathlib import Path

import psycopg2
from dotenv import load_dotenv


# Locate project root and load credentials
PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

# Create raw data directory
OUTPUT_DIR = PROJECT_ROOT / "data" / "raw"
OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

# Supabase connection settings
config = {
    "host": os.getenv("SOURCE_DB_HOST"),
    "port": os.getenv("SOURCE_DB_PORT"),
    "dbname": os.getenv("SOURCE_DB_NAME"),
    "user": os.getenv("SOURCE_DB_USER"),
    "password": os.getenv("SOURCE_DB_PASSWORD"),
    "sslmode": "require",
}

# Source tables
TABLES = [
    "customers",
    "addresses",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments",
]


def extract_tables():
    conn = None

    try:
        conn = psycopg2.connect(**config)
        print("Connected to Supabase successfully!")

        with conn.cursor() as cursor:
            for table in TABLES:
                query = f'SELECT * FROM shop."{table}"'
                cursor.execute(query)

                columns = [desc[0] for desc in cursor.description]
                rows = cursor.fetchall()

                output_file = OUTPUT_DIR / f"{table}.csv"

                with open(
                    output_file,
                    "w",
                    newline="",
                    encoding="utf-8"
                ) as file:
                    writer = csv.writer(file)
                    writer.writerow(columns)
                    writer.writerows(rows)

                print(f"{table}: {len(rows):,} records extracted")

        print("\nExtraction completed successfully!")

    except Exception as error:
        print("Extraction failed:", error)
        raise

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    extract_tables()

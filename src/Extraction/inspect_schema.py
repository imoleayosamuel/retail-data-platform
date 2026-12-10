import os
from pathlib import Path

import psycopg2
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

config = {
    "host": os.getenv("SOURCE_DB_HOST"),
    "port": os.getenv("SOURCE_DB_PORT"),
    "dbname": os.getenv("SOURCE_DB_NAME"),
    "user": os.getenv("SOURCE_DB_USER"),
    "password": os.getenv("SOURCE_DB_PASSWORD"),
    "sslmode": "require",
}

TABLES = [
    "customers",
    "addresses",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments",
]


def inspect_schema():
    conn = None

    try:
        conn = psycopg2.connect(**config)

        with conn.cursor() as cursor:

            for table in TABLES:
                print("\n" + "=" * 60)
                print(f"TABLE: {table.upper()}")
                print("=" * 60)

                cursor.execute("""
                    SELECT
                        column_name,
                        data_type,
                        is_nullable,
                        column_default
                    FROM information_schema.columns
                    WHERE table_schema = 'shop'
                    AND table_name = %s
                    ORDER BY ordinal_position;
                """, (table,))

                for column in cursor.fetchall():
                    print(column)

            print("\n" + "=" * 60)
            print("PRIMARY AND FOREIGN KEY RELATIONSHIPS")
            print("=" * 60)

            cursor.execute("""
                SELECT
                    tc.table_name,
                    tc.constraint_type,
                    kcu.column_name,
                    ccu.table_name AS referenced_table,
                    ccu.column_name AS referenced_column
                FROM information_schema.table_constraints tc
                JOIN information_schema.key_column_usage kcu
                    ON tc.constraint_name = kcu.constraint_name
                    AND tc.table_schema = kcu.table_schema
                LEFT JOIN information_schema.constraint_column_usage ccu
                    ON tc.constraint_name = ccu.constraint_name
                    AND tc.table_schema = ccu.table_schema
                WHERE tc.table_schema = 'shop'
                AND tc.constraint_type IN ('PRIMARY KEY', 'FOREIGN KEY')
                ORDER BY tc.table_name, tc.constraint_type;
            """)

            for relationship in cursor.fetchall():
                print(relationship)

        print("\nSchema inspection completed!")

    except Exception as error:
        print("Inspection failed:", error)

    finally:
        if conn:
            conn.close()


if __name__ == "__main__":
    inspect_schema()

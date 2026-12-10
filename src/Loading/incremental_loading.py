
import os
import sys
from pathlib import Path

import psycopg2
from psycopg2 import sql
from psycopg2.extras import execute_values
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

TABLES = {
    "customers": "customer_id",
    "addresses": "address_id",
    "categories": "category_id",
    "products": "product_id",
    "orders": "order_id",
    "order_items": "order_item_id",
    "payments": "payment_id",
}

BATCH_SIZE = 500


def connect_source():
    return psycopg2.connect(
        host=os.getenv("SOURCE_DB_HOST"),
        port=os.getenv("SOURCE_DB_PORT"),
        dbname=os.getenv("SOURCE_DB_NAME"),
        user=os.getenv("SOURCE_DB_USER"),
        password=os.getenv("SOURCE_DB_PASSWORD"),
        sslmode="require",
        connect_timeout=15,
    )


def connect_warehouse():
    return psycopg2.connect(
        host=os.getenv("WAREHOUSE_DB_HOST"),
        port=os.getenv("WAREHOUSE_DB_PORT"),
        dbname=os.getenv("WAREHOUSE_DB_NAME"),
        user=os.getenv("WAREHOUSE_DB_USER"),
        password=os.getenv("WAREHOUSE_DB_PASSWORD"),
        connect_timeout=15,
    )


def incremental_load():
    source_conn = connect_source()
    warehouse_conn = connect_warehouse()

    try:
        with warehouse_conn.cursor() as warehouse_cursor:

            for table, primary_key in TABLES.items():
                print(f"\nProcessing {table}...")

                # Create a unique index for safe upserts.
                index_name = f"ux_raw_{table}_{primary_key}"

                warehouse_cursor.execute(
                    sql.SQL(
                        "CREATE UNIQUE INDEX IF NOT EXISTS {} "
                        "ON raw.{} ({})"
                    ).format(
                        sql.Identifier(index_name),
                        sql.Identifier(table),
                        sql.Identifier(primary_key),
                    )
                )

                # Find the latest timestamp already loaded.
                warehouse_cursor.execute(
                    sql.SQL(
                        "SELECT MAX(updated_at::timestamptz) "
                        "FROM raw.{}"
                    ).format(sql.Identifier(table))
                )

                watermark = warehouse_cursor.fetchone()[0]

                # Read new or recently updated source records.
                with source_conn.cursor() as source_cursor:

                    if watermark is None:
                        source_cursor.execute(
                            sql.SQL("SELECT * FROM shop.{}").format(
                                sql.Identifier(table)
                            )
                        )
                    else:
                        source_cursor.execute(
                            sql.SQL(
                                "SELECT * FROM shop.{} "
                                "WHERE updated_at::timestamptz >= %s "
                                "ORDER BY updated_at::timestamptz, {}"
                            ).format(
                                sql.Identifier(table),
                                sql.Identifier(primary_key),
                            ),
                            (watermark,),
                        )

                    columns = [
                        description.name
                        for description in source_cursor.description
                    ]

                    if primary_key not in columns or "updated_at" not in columns:
                        raise ValueError(
                            f"Required columns missing from {table}"
                        )

                    update_columns = [
                        column
                        for column in columns
                        if column != primary_key
                    ]

                    insert_query = sql.SQL(
                        "INSERT INTO raw.{} ({}) VALUES %s "
                        "ON CONFLICT ({}) DO UPDATE SET {}"
                    ).format(
                        sql.Identifier(table),
                        sql.SQL(", ").join(
                            sql.Identifier(column) for column in columns
                        ),
                        sql.Identifier(primary_key),
                        sql.SQL(", ").join(
                            sql.SQL("{} = EXCLUDED.{}").format(
                                sql.Identifier(column),
                                sql.Identifier(column),
                            )
                            for column in update_columns
                        ),
                    )

                    processed = 0

                    while True:
                        rows = source_cursor.fetchmany(BATCH_SIZE)

                        if not rows:
                            break

                        execute_values(
                            warehouse_cursor,
                            insert_query.as_string(warehouse_conn),
                            rows,
                            page_size=BATCH_SIZE,
                        )

                        processed += len(rows)

                print(f"Records processed: {processed}")

        warehouse_conn.commit()
        print("\nIncremental loading completed successfully.")

    except Exception as error:
        warehouse_conn.rollback()
        print(f"\nIncremental loading failed: {error}")
        raise

    finally:
        source_conn.close()
        warehouse_conn.close()


if __name__ == "__main__":
    try:
        incremental_load()
    except Exception:
        sys.exit(1)


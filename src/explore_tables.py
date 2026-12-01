import os
from dotenv import load_dotenv
import psycopg2

load_dotenv()

conn = psycopg2.connect(
    host=os.getenv("SOURCE_DB_HOST"),
    port=os.getenv("SOURCE_DB_PORT"),
    dbname=os.getenv("SOURCE_DB_NAME"),
    user=os.getenv("SOURCE_DB_USER"),
    password=os.getenv("SOURCE_DB_PASSWORD"),
    sslmode="require",
)

tables = ["addresses", "categories", "customers", "order_items", "orders", "payments", "products"]

with conn.cursor() as cur:
    for t in tables:
        cur.execute(f"select count(*) from shop.{t}")
        total = cur.fetchone()[0]
        print(f"=== {t}: {total} rows ===")

        cur.execute(
            "select column_name, data_type from information_schema.columns "
            "where table_schema = 'shop' and table_name = %s order by ordinal_position",
            (t,),
        )
        for name, dtype in cur.fetchall():
            cur.execute(f'select count(*) from shop.{t} where "{name}" is null')
            missing = cur.fetchone()[0]
            print(f"  {name} ({dtype}): {missing} missing")
        print()

conn.close()

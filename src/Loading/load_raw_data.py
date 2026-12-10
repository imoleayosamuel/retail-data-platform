import os
from pathlib import Path

import pandas as pd
from dotenv import load_dotenv
from sqlalchemy import create_engine, URL

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

DATA_DIR = PROJECT_ROOT / "data" / "raw"

tables = [
    "customers",
    "addresses",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments"
]

connection_url = URL.create(
    "postgresql+psycopg2",
    username=os.getenv("WAREHOUSE_DB_USER"),
    password=os.getenv("WAREHOUSE_DB_PASSWORD"),
    host=os.getenv("WAREHOUSE_DB_HOST"),
    port=int(os.getenv("WAREHOUSE_DB_PORT")),
    database=os.getenv("WAREHOUSE_DB_NAME")
)

engine = create_engine(connection_url)


def load_tables():

    try:
        for table in tables:

            file_path = DATA_DIR / f"{table}.csv"

            df = pd.read_csv(file_path)

            df.to_sql(
                name=table,
                con=engine,
                schema="raw",
                if_exists="replace",
                index=False,
                chunksize=1000
            )

            print(f"{table}: {len(df):,} records loaded")

        print("\nAll tables loaded successfully!")

    except Exception as error:
        print("Loading failed:", error) raise

    finally:
        engine.dispose()


if __name__ == "__main__":
    load_tables()

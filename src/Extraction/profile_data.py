import pandas as pd
from pathlib import Path

# Locate project directories
PROJECT_ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = PROJECT_ROOT / "data" / "raw"

TABLES = [
    "customers",
    "addresses",
    "categories",
    "products",
    "orders",
    "order_items",
    "payments"
]


def profile_tables():

    for table in TABLES:

        file_path = DATA_DIR / f"{table}.csv"

        print("\n" + "=" * 60)
        print(f"DATA PROFILE: {table.upper()}")
        print("=" * 60)

        df = pd.read_csv(file_path)

        print(f"Total rows: {len(df)}")
        print(f"Total columns: {len(df.columns)}")

        print("\nColumn names:")
        print(list(df.columns))

        print("\nData types:")
        print(df.dtypes)

        print("\nMissing values:")
        print(df.isnull().sum())

        print(f"\nDuplicate rows: {df.duplicated().sum()}")


if __name__ == "__main__":
    profile_tables()

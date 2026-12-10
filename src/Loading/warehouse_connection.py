
import os
import psycopg2
from pathlib import Path
from dotenv import load_dotenv

PROJECT_ROOT = Path(__file__).resolve().parents[2]
load_dotenv(PROJECT_ROOT / ".env", override=True)

try:
    conn = psycopg2.connect(
        host=os.getenv("WAREHOUSE_DB_HOST"),
        port=os.getenv("WAREHOUSE_DB_PORT"),
        dbname=os.getenv("WAREHOUSE_DB_NAME"),
        user=os.getenv("WAREHOUSE_DB_USER"),
        password=os.getenv("WAREHOUSE_DB_PASSWORD")
    )

    print("Warehouse connected successfully!")

    with conn.cursor() as cursor:
        cursor.execute("SELECT current_database()")
        print("Database:", cursor.fetchone()[0])

    conn.close()

except Exception as error:
    print("Warehouse connection failed:", error)


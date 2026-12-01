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

with conn.cursor() as cur:
    cur.execute("select table_name from information_schema.tables where table_schema = 'shop' order by table_name;")
    for row in cur.fetchall():
        print(row[0])

conn.close()


import psycopg2
import os
from dotenv import load_dotenv

load_dotenv()

# Override DB name to check 'ciroh'
PG_DB = "ciroh"
PG_HOST = os.getenv("POSTGRES_HOST", "localhost")
PG_USER = os.getenv("POSTGRES_USER", "postgres")
PG_PASS = os.getenv("POSTGRES_PASSWORD", "postgres")

try:
    conn = psycopg2.connect(
        dbname=PG_DB,
        user=PG_USER,
        password=PG_PASS,
        host=PG_HOST
    )
    cur = conn.cursor()
    
    # Check for schemas
    cur.execute("SELECT schema_name FROM information_schema.schemata WHERE schema_name = 'flai';")
    schema = cur.fetchone()
    if schema:
        print(f"Schema 'flai' exists in database '{PG_DB}'.")
        
        # List tables in flai schema
        cur.execute("SELECT table_name FROM information_schema.tables WHERE table_schema = 'flai';")
        tables = cur.fetchall()
        if tables:
            print("Tables found in 'flai' schema:")
            for table in tables:
                print(f" - {table[0]}")
        else:
            print("No tables found in 'flai' schema.")
    else:
        print(f"Schema 'flai' DOES NOT exist in database '{PG_DB}'.")

    cur.close()
    conn.close()

except Exception as e:
    print(f"Failed to connect or query '{PG_DB}': {e}")

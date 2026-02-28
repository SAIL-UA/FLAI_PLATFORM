#!/bin/bash
set -e

# Wait for postgres to be ready
echo "Waiting for PostgreSQL at ${POSTGRES_HOST}:5432..."
for i in $(seq 1 30); do
    if .venv/bin/python3 -c "
import psycopg2, os
try:
    conn = psycopg2.connect(
        host=os.environ['POSTGRES_HOST'],
        database=os.environ.get('POSTGRES_DB', 'flai_map'),
        user=os.environ['POSTGRES_USER'],
        password=os.environ['POSTGRES_PASSWORD']
    )
    conn.close()
    exit(0)
except:
    exit(1)
" 2>/dev/null; then
        echo "PostgreSQL is ready."
        break
    fi
    echo "Waiting... ($i/30)"
    sleep 2
done

# Check if data is already populated (check for counties table having rows)
NEEDS_POPULATE=$(.venv/bin/python3 -c "
import psycopg2, os
try:
    conn = psycopg2.connect(
        host=os.environ['POSTGRES_HOST'],
        database=os.environ.get('POSTGRES_DB', 'flai_map'),
        user=os.environ['POSTGRES_USER'],
        password=os.environ['POSTGRES_PASSWORD']
    )
    cur = conn.cursor()
    cur.execute(\"SELECT COUNT(*) FROM flai.tclcounties\")
    count = cur.fetchone()[0]
    conn.close()
    print('no' if count > 0 else 'yes')
except:
    print('yes')
" 2>/dev/null)

if [ "$NEEDS_POPULATE" = "yes" ]; then
    echo "Populating flai_map database with initial data..."
    cd /app/AI_assistance_map/collected_data_db
    ../.venv/bin/python3 populate_db.py 2>&1 || echo "Warning: populate_db.py had errors (some may be expected)"
    cd /app
    echo "Database population complete."
else
    echo "Database already populated, skipping."
fi

# Start the Node.js server
exec node server.js

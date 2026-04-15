import psycopg2

conn = psycopg2.connect(
    host="db-postgresql-blr1-03991-do-user-22261195-0.f.db.ondigitalocean.com",
    port=25060,
    dbname="defaultdb",
    user="doadmin",
    password="YOUR_PASSWORD_HERE",
    sslmode="require"
)

cursor = conn.cursor()

# Test query
cursor.execute("SELECT 1;")
result = cursor.fetchone()

print("✅ DB Connected Successfully:", result)

cursor.close()
conn.close()
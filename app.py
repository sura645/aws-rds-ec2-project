import mysql.connector

# RDS connection details
db = mysql.connector.connect(
    host="YOUR-RDS-ENDPOINT",
    user="admin",
    password="YOUR-PASSWORD",
    database="testdb"
)

cursor = db.cursor()

# Fetch data

cursor.execute("SELECT * FROM users")

for row in cursor.fetchall():
    print(row)

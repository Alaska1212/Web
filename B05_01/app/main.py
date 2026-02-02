import os
import mysql.connector
import random

DB_HOST = os.getenv("DB_HOST")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASS = os.getenv("DB_PASS")

conn = mysql.connector.connect(
    host=DB_HOST,
    user=DB_USER,
    password=DB_PASS,
    database=DB_NAME
)

cursor = conn.cursor()

cursor.execute("""
CREATE TABLE IF NOT EXISTS test_data (
    id INT AUTO_INCREMENT PRIMARY KEY,
    value INT
);
""")

# додаємо 2 записи
for _ in range(2):
    value = random.randint(1, 100)
    cursor.execute(
        "INSERT INTO test_data (value) VALUES (%s)",
        (value,)
    )

conn.commit()

cursor.execute("SELECT * FROM test_data;")
rows = cursor.fetchall()

print("\n=== Дані в таблиці test_data ===")
for row in rows:
    print(f"({row[0]}, {row[1]})")


cursor.close()
conn.close()

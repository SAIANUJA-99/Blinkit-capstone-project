

import mysql.connector
import re
import csv

# Read original dataset
with open("load_data.sql", "r", encoding="utf-8") as file:
    sql = file.read()

original_orders = []

pattern = r"INSERT\s+INTO\s+orders\s*\([^)]*\)\s*VALUES\s*(.*?);"

for match in re.finditer(pattern, sql, re.IGNORECASE | re.DOTALL):
    for item in re.findall(r"\(([^()]*)\)", match.group(1)):
        values = next(csv.reader(
            [item], skipinitialspace=True, quotechar="'"
        ))

        row = []
        for value in values:
            value = value.strip()
            if value.isdigit():
                row.append(int(value))
            else:
                row.append(value)

        original_orders.append(tuple(row))

# Connect to MySQL
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="blinkit_ops"
)

cursor = connection.cursor()

cursor.execute("SELECT order_id FROM orders")
existing_ids = {row[0] for row in cursor.fetchall()}

missing = [
    row for row in original_orders
    if row[0] not in existing_ids
]

print("Missing orders:", len(missing))

if len(missing) == 33 and all(len(row) == 11 for row in missing):

    query = """
    INSERT INTO orders (
        order_id, store_id, category_id, order_week,
        order_hour, day_part, pick_minutes, ride_minutes,
        delivery_minutes, within_10_min, order_value_inr
    ) VALUES (%s, %s, %s, %s, %s, %s, %s, %s, %s, %s, %s)
    """

    cursor.executemany(query, missing)
    connection.commit()

    print("33 missing orders recovered successfully!")

else:
    print("Unexpected data. No records inserted.")

cursor.close()
connection.close()



import mysql.connector

# Connect to MySQL database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="blinkit_ops"
)

print("Database connected successfully!")

# Create cursor
cursor = connection.cursor(dictionary=True)

# Get orders data
cursor.execute("""
    SELECT delivery_minutes, within_10_min
    FROM orders
""")

orders = cursor.fetchall()

print("Total orders:", len(orders))

# Close connection
cursor.close()
connection.close()
def segment_stats(rows):
    n = len(rows)

    compliant_count = 0
    total_delivery = 0

    for row in rows:
        delivery = row["delivery_minutes"]

        if delivery <= 10:
            compliant_count += 1

        total_delivery += delivery

    compliance_pct = (compliant_count / n) * 100
    mean_delivery = total_delivery / n

    # Standard deviation
    squared_differences = 0

    for row in rows:
        difference = row["delivery_minutes"] - mean_delivery
        squared_differences += difference ** 2

    variance = squared_differences / n
    std_dev = variance ** 0.5

    # Mode
    frequency = {}

    for row in rows:
        delivery = row["delivery_minutes"]

        if delivery in frequency:
            frequency[delivery] += 1
        else:
            frequency[delivery] = 1

    mode = max(frequency, key=frequency.get)

    return (n, compliance_pct, mean_delivery, std_dev, mode)
def segment_stats(rows):
    n = len(rows)

    compliant_count = 0
    total_delivery = 0

    for row in rows:
        delivery = row["delivery_minutes"]

        if delivery <= 10:
            compliant_count += 1

        total_delivery += delivery

    compliance_pct = (compliant_count / n) * 100
    mean_delivery = total_delivery / n

    # Standard deviation
    squared_differences = 0

    for row in rows:
        difference = row["delivery_minutes"] - mean_delivery
        squared_differences += difference ** 2

    variance = squared_differences / n
    std_dev = variance ** 0.5

    # Mode
    frequency = {}

    for row in rows:
        delivery = row["delivery_minutes"]

        if delivery in frequency:
            frequency[delivery] += 1
        else:
            frequency[delivery] = 1

    mode = max(frequency, key=frequency.get)

    return (n, compliance_pct, mean_delivery, std_dev, mode)

print("Total orders in Python:", len(orders))

print("Statistics for all orders:")
print(segment_stats(orders))

# Check compliance flag disagreements
disagreement_count = 0

for row in orders:
    computed_flag = row["delivery_minutes"] <= 10

    if computed_flag != bool(row["within_10_min"]):
        disagreement_count += 1

print("Compliance flag disagreements:", disagreement_count)
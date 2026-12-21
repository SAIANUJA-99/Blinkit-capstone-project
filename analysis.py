<<<<<<< HEAD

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


from generate_data import build_dataset
import statistics
# Load dataset
data = build_dataset()

orders = data["orders"]
stores = data["dark_stores"]
clusters = data["clusters"]
categories = data["categories"]

print("Total orders:", len(orders))
 
 
 
 # Store ID to cluster name
cluster_id_to_name = {
    c["cluster_id"]: c["cluster_name"]
    for c in clusters
}

store_id_to_cluster = {
    s["store_id"]: cluster_id_to_name[s["cluster_id"]]
    for s in stores
}

# Category ID to category name
category_id_to_name = {
    c["category_id"]: c["category_name"]
    for c in categories
}# Create four grouping dictionaries

by_hour = {}
by_cluster = {}
by_category = {}
by_day_part = {}

for order in orders:

    hour = order["order_hour"]

    cluster = store_id_to_cluster[order["store_id"]]

    category = category_id_to_name[order["category_id"]]

    day_part = order["day_part"]

    by_hour.setdefault(hour, []).append(order)

    by_cluster.setdefault(cluster, []).append(order)

    by_category.setdefault(category, []).append(order)

    by_day_part.setdefault(day_part, []).append(order)
    
    def print_segment_table(title, groups):
        print("\n" + "=" * 95)
        print(title)
        print("-" * 95)
        
        print("{:<20} {:>10} {:>15} {:>15} {:>15} {:>12}".format(
        "Segment",
        "Orders",
        "Compliance %",
        "Mean Minutes",
        "Std Deviation",
        "Mode"
    ))
    groups ={}    
    
    for order in orders:
        segment = order["day_part"]
    if segment not in groups:
        groups[segment] = []

    groups[segment].append(order)
    for segment in sorted (groups):
        group_orders = groups[segment]
        count = len(group_orders)

        compliance = (
            sum(o["within_10_min"] for o in group_orders)
            / count
        ) * 100

        delivery_times = [
            order["delivery_minutes"] for order in group_orders
        ]
        mean_delivery = []
            
    delivery_times = [order["delivery_minutes"] for order in group_orders]

    mean_delivery = statistics.mean(delivery_times) if delivery_times else 0

    if len(delivery_times) >= 2:
     std_delivery = statistics.stdev(delivery_times)
    else:
     std_delivery = 0
# Table 1: Orders by hour
print_segment_table("ORDERS BY HOUR", by_hour)

# Table 2: Orders by cluster
print_segment_table("ORDERS BY CLUSTER", by_cluster)

# Table 3: Orders by category
print_segment_table("ORDERS BY CATEGORY", by_category)

# Table 4: Orders by day part
print_segment_table("ORDERS BY DAY PART", by_day_part)



# Find lowest and highest compliance hours

hour_compliance = {}

for hour, group_orders in by_hour.items():

    if len(group_orders) >= 100:

        compliance = (
            sum(o["within_10_min"] for o in group_orders)
            / len(group_orders)
        ) * 100

        hour_compliance[hour] = compliance


lowest_hour = min(hour_compliance, key=hour_compliance.get)

highest_hour = max(hour_compliance, key=hour_compliance.get)

print("\nHOUR COMPLIANCE ANALYSIS")

print("Lowest compliance hour:",
      lowest_hour,
      "Compliance:",
      round(hour_compliance[lowest_hour], 2), "%")

print("Highest compliance hour:",
      highest_hour,
      "Compliance:",
      round(hour_compliance[highest_hour], 2), "%")




# Cells: group orders by cluster and day_part

cells = {}

for order in orders:
    cluster_name = store_id_to_cluster[order["store_id"]]
    day_part_name = order["day_part"]

    key = (cluster_name, day_part_name)

    if key not in cells:
        cells[key] = []

    cells[key].append(order)

print("Total cells:", len(cells))

print("\n" + "=" * 100)
print("CELL-WISE COMPLIANCE ANALYSIS")
print("=" * 100)

print("{:<20} {:<15} {:>10} {:>15}".format(
    "Cluster",
    "Day Part",
    "Orders",
    "Compliance %"
))

for key in sorted(cells):
    cell_orders = cells[key]

    count = len(cell_orders)
    compliant = 0

    for order in cell_orders:
      print(order.keys())
      break
      if order["on_time"] == 1:
            compliant += 1

    compliance = (compliant / count) * 100

    print("{:<20} {:<15} {:>10} {:>14.2f}%".format(
        key[0],
        key[1],
        count,
        compliance
    ))
    qualifying = []

for key in cells:
    cell_orders = cells[key]

    if len(cell_orders) >= 100:
        qualifying.append(key)

print("\nTotal qualifying cells:", len(qualifying))

top_three = []

remaining = qualifying.copy()

for rank in range(3):

    lowest_key = None
    lowest_compliance = 101

    for key in remaining:
        cell_orders = cells[key]

        count = len(cell_orders)
        compliant = 0

        for order in cell_orders:
            if order.get("with_ in_10") == 1:
                compliant += 1

        compliance = (compliant / count) * 100

        if compliance < lowest_compliance:
            lowest_compliance = compliance
            lowest_key = key

    if lowest_key is not None:
        top_three.append((lowest_key, lowest_compliance))
        remaining.remove(lowest_key)
        print("\nTHREE BOTTLENECK CELLS")
print("=" * 100)

for rank, item in enumerate(top_three, start=1):

    key = item[0]
    compliance = item[1]

    cell_orders = cells[key]

    late_orders = 0
    for order in cell_orders:
     print("AVAILABLE ORDER KEYS:")
     print(list(order.keys()))
    break  
        
    if order["on_time"] == 0:
            late_orders += 1

    print(
        rank,
        key,
        "Orders:", len(cell_orders),
        "Compliance:", round(compliance, 2),
        "Late Orders:", late_orders
    )
    lowest_excluded = None
lowest_excluded_compliance = 101

for key in cells:

    cell_orders = cells[key]

    if len(cell_orders) < 100:

        count = len(cell_orders)
        compliant = 0

        for order in cell_orders:
            if order["within_10_min"] == 1:
                compliant += 1

        compliance = (compliant / count) * 100

        if compliance < lowest_excluded_compliance:
            lowest_excluded_compliance = compliance
            lowest_excluded = key

if lowest_excluded is not None:

    print("\nLOWEST-COMPLIANCE EXCLUDED CELL")
    print("Cell:", lowest_excluded)
    print("Orders:", len(cells[lowest_excluded]))
    print("Compliance:", round(lowest_excluded_compliance, 2))
    


=======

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
>>>>>>> e0b61eb4d97a586fa3497128c58e6cf12095dc50

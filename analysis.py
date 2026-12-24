 

import mysql.connector

# Connect to MySQL database
connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="blinkit_ops"
)
print("Database connected successfully!")

# Fetch all orders from database
cursor = connection.cursor(dictionary=True, buffered=True)

cursor.execute("SELECT * FROM orders")

orders = cursor.fetchall()

print("Total orders loaded:", len(orders))


# Create cursor
cursor = connection.cursor(dictionary=True)



import mysql.connector

connection = mysql.connector.connect(
    host="localhost",
    user="root",
    password="root",
    database="blinkit_ops"
)

print("Database connected successfully!")



cursor = connection.cursor(dictionary=True)

# Get categories data
cursor.execute("""
    SELECT category_id, category_name
    FROM categories
""")

categories = cursor.fetchall()

# Create category lookup dictionary
category_lookup = {}

for row in categories:
    category_lookup[row["category_id"]] = row["category_name"]

print("Category lookup:", category_lookup)


# Create store lookup dictionaries

store_id_to_city = {}
store_id_to_cluster = {}

cursor.execute("""
    SELECT
        ds.store_id,
        cl.city,
        cl.cluster_name
    FROM dark_stores ds
    JOIN clusters cl
        ON ds.cluster_id = cl.cluster_id
""")

store_rows = cursor.fetchall()

for row in store_rows:
    store_id_to_city[row["store_id"]] = row["city"]
    store_id_to_cluster[row["store_id"]] = row["cluster_name"]

print("Store city:", store_id_to_city)
print("Store cluster:", store_id_to_cluster)


# Get orders data




# Group orders by hour
# hour_groups = {}
# for order in orders:
# hour = order["order_hour"]
# if hour not in hour_groups:
# hour_groups[hour] = []
# hour_groups[hour].append(order)
# print("Total hours grouped:", len(hour_groups))


# Segment statistics function


def segment_stats(rows):

    n = len(rows)

    if n == 0:
        return (0, 0, 0, 0, None)

    compliant_count = 0
    total_delivery = 0

    # Compliance and mean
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
        frequency[delivery] = frequency.get(delivery, 0) + 1

    mode = max(frequency, key=frequency.get)

    return (n, compliance_pct, mean_delivery, std_dev, mode)

# Group orders by cell

cell_orders = {}

for order in orders:

    store_id = order["store_id"]
    cluster_name = store_id_to_cluster[store_id]

    category_id = order["category_id"]
    category_name = category_lookup[category_id]

    cell = (
        order["order_hour"],
        cluster_name,
        category_name,
        order["day_part"]
    )
    
    # Create category lookup dictionary
category_id_to_name = {}


cursor.execute("""
    SELECT category_id, category_name
    FROM categories
""")

for row in cursor.fetchall():
    category_id_to_name[row["category_id"]] = row["category_name"]


# Group orders by category
for cell, cell_order_list in cell_orders.items():

    category_groups = {}

    for order in cell_order_list:

        category_id = order["category_id"]
        category_name = category_id_to_name[category_id]

        if category_name not in category_groups:
            category_groups[category_name] = []

        category_groups[category_name].append(order)


print("\nCategory Analysis")


print("{:<25} {:>12} {:>16} {:>16}".format(
    "Category",
    "Orders",
    "Compliance %",
    "Gap"
))

category_drivers = []

category_drivers = []
for category_name in sorted(category_groups):
    
# Group orders by category
  category_groups = {}

for order in orders:
    category_id = order["category_id"]
    category_name = category_lookup[category_id]

    if category_name not in category_groups:
        category_groups[category_name] = []

    category_groups[category_name].append(order)
for category_name in sorted(category_groups):

    category_orders = category_groups[category_name]
    category_count = len(category_orders)

    if category_count >= 20:

        category_compliant = sum(
            order["within_10_min"]
            for order in category_orders
        )

        category_compliance = (
            category_compliant / category_count
        ) * 100

    category_orders = category_groups[category_name]
    category_count = len(category_orders)

    # Continue category calculations here



        # Only categories with at least 20 orders
    if category_count >= 20:

            category_compliant = sum(
                order["within_10_min"]
                for order in category_orders
            )

            category_compliance = (
                category_compliant / category_count
            ) * 100
            cell_compliance = 85.5
            category_compliance = 80.0
            gap = cell_compliance - category_compliance
            print("Compliance gap:", gap)
    compliant_count = 0

for order in category_orders:
    delivery = order["delivery_minutes"]

    if delivery <= 10:
        compliant_count += 1

compliance_pct = (
    compliant_count / category_count * 100
    if category_count > 0 else 0
)
print("{:<25} {:>12} {:>15.2f}% {:>15.2f}".format(
    category_name,
    category_count,
    compliance_pct,
    gap
))
    
    # Print category-driven result
    # if len(category_drivers)
    # print("\ncategory-driven: yes")

category_name, category_orders in category_drivers

            # Orders belonging to the responsible category
category_pick_mean = sum(
                order["pick_minutes"]
                for order in category_orders
            ) / len(category_orders)

            # All other orders in the same cell
other_orders = [
                order for order in cell_orders
                if category_id_to_name[order["category_id"]]
                != category_name
            ]

if len(other_orders) > 0:

                other_pick_mean = sum(
                    order["pick_minutes"]
                    for order in other_orders
                ) / len(other_orders)

                print(
                    "Category: {}".format(category_name)
                )

                print(
                    "Category mean pick minutes: {:.2f}".format(
                        category_pick_mean
                    )
                )

                print(
    "Other orders mean pick minutes: {:.2f}".format(
        other_pick_mean
    )
)


print("\ncategory-driven: no")
print("\n" + "=")
print("BOTTLENECK ANALYSIS COMPLETED")
print("=" * 110) 

# CITY-WISE COMPLIANCE DECLINE:
# ALL ORDERS vs OUTSIDE TOP 3 BOTTLENECK PATTERNS

# Three bottleneck patterns identified earlier.
# top_three contains ((cluster_name, day_part), complia

# Store ID to city and cluster mapping
# cursor.execute("""
# SELECT
# ds.store_id,
# c.city,
# cl.cluster_name
# FROM dark_stores ds
# OIN clusters cl
# ON ds.cluster_id = cl.cluster_id
# JOIN cities c
# ON ds.city_id = c.city_id
# "")
# store_id_to_city = {}
# store_id_to_cluster = {}
# for row in cursor.fetchall():
# store_id_to_city[row["store_id"]] = row["city"]
# store_id_to_cluster[row["store_id"]] = row["cluster_name"]
# cursor.execute("SELECT * FROM orders")
# rows = cursor.fetchall()
# columns = [desc[0] for desc in cursor.description]
# orders = [
    # dict(zip(columns, row))
    # for row in rows]
    # print("Total orders:", len(orders))
    # print("Columns:", orders[0].keys())
    # print("First order:", orders[0])

    
 # Print store lookup dictionaries   
 # print("Store city:", store_id_to_city)
 # print("Store cluster:", store_id_to_cluster)
 # print("Total cluster mappings:", len(store_id_to_cluster))


# Group orders by cluster and day part
# cell_orders = {}
# for order in orders:
store_id = order["store_id"]
cluster_name = store_id_to_cluster[store_id]
category_id = order["category_id"]
category_name = category_lookup[category_id]
cell = (
        order["order_hour"],
        cluster_name,
        category_name,
        
)

if cell not in cell_orders:
        cell_orders[cell] = []

cell_orders[cell].append(order)

print("Total grouped cells:", len(cell_orders))


# Fetch all orders only once
cursor.execute("SELECT * FROM orders")
orders = cursor.fetchall()

print("Total orders loaded:", len(orders))

# Group orders city-wise
city_orders = {}

for order in orders:
    store_id = order["store_id"]

    city = store_id_to_city[store_id]

    if city not in city_orders:
        city_orders[city] = []

    city_orders[city].append(order)

# Print city-wise order counts
for city, city_order_list in city_orders.items():
    print(city, ":", len(city_order_list))


# Calculate compliance
def calculate_compliance(order_list):

    count = len(order_list)

    if count == 0:
        return 0, 0

    compliant = sum(
        1 for order in order_list
        if order["within_10_min"] == 1
    )

    percentage = (compliant / count) * 100

    return count, percentage



# City-wise compliance report

print("\n" + "=" * 110)
print("CITY-WISE COMPLIANCE DECLINE ANALYSIS")
print("=" * 110)

print("{:<18} {:<22} {:>10} {:>12} {:>10}".format(
    "City",
    "Order Group",
    "Orders",
    "Compliance %",
    "Late Orders"
))

print("-" * 110)


for city in sorted(city_orders):

    order_list = city_orders[city]

    total_orders, compliance_pct = calculate_compliance(
        order_list
    )

    compliant_orders = sum(
        1 for order in order_list
        if order["within_10_min"] == 1
    )

    late_orders = total_orders - compliant_orders

    print("{:<18} {:<22} {:>10} {:>11.2f}% {:>10}".format(
        city,
        "All Orders",
        total_orders,
        compliance_pct,
        late_orders
    ))


print("=" * 110)


# Early weeks vs Late weeks comparison

print("\nEARLY WEEKS VS LATE WEEKS")

print("{:<18} {:>15} {:>15} {:>15}".format(
    "City",
    "Early Compliance",
    "Late Compliance",
    "Decline"
))

for city in sorted(city_orders):

    all_orders = city_orders[city]

    early_all = [
        order for order in all_orders
        if order["order_week"] in (1, 2)
    ]

    late_all = [
        order for order in all_orders
        if order["order_week"] in (7, 8)
    ]

    early_count, early_compliance = calculate_compliance(
        early_all
    )

    late_count, late_compliance = calculate_compliance(
        late_all
    )

    decline = early_compliance - late_compliance

    print("{:<18} {:>14.2f}% {:>14.2f}% {:>14.2f}".format(
        city,
        early_compliance,
        late_compliance,
        decline
    ))


print("\nCITY-WISE ANALYSIS COMPLETED")


    




# C1 - City-wise Compliance Analysis

city_groups = {}

for order in orders:
    city = store_id_to_city[order["store_id"]]

    if city not in city_groups:
        city_groups[city] = []

    city_groups[city].append(order)

print("\n========== C1: CITY-WISE ANALYSIS ==========")

print("{:<20} {:>10} {:>15} {:>20}".format(
    "City",
    "Orders",
    "Compliance %",
    "Avg Delivery"
))

for city in sorted(city_groups):
    city_orders = city_groups[city]

    total_orders = len(city_orders)
    compliant_orders = 0
    total_delivery = 0

    for order in city_orders:
        if order["within_10_min"] == 1:
            compliant_orders += 1

        total_delivery += order["delivery_minutes"]

    compliance_pct = (compliant_orders / total_orders) * 100
    avg_delivery = total_delivery / total_orders

    print("{:<20} {:>10} {:>14.2f}% {:>18.2f}".format(
        city,
        total_orders,
        compliance_pct,
        avg_delivery
    ))

print("\nCity grouping validation:")
print("Total city orders:", sum(len(v) for v in city_groups.values()))
print("City groups:", {
    city: len(city_groups[city])
    for city in sorted(city_groups)
})

 
# C2 - City-wise Analysis

city_groups = {}

# C2 - City-wise Analysis

city_groups = {}

# Group orders by city
for order in orders:
    city = store_id_to_city[order["store_id"]]

    if city not in city_groups:
        city_groups[city] = []

    city_groups[city].append(order)


print("\n========== C2: CITY-WISE ANALYSIS ==========")

print("{:<20} {:>10} {:>15} {:>20}".format(
    "City",
    "Orders",
    "Compliance %",
    "Avg Delivery"
))

for city in sorted(city_groups):
    city_orders = city_groups[city]

    total_orders = len(city_orders)
    compliant_orders = 0
    total_delivery = 0

    for order in city_orders:
        delivery = order["delivery_minutes"]

        if delivery <= 10:
            compliant_orders += 1

        total_delivery += delivery

    compliance_pct = (compliant_orders / total_orders) * 100
    avg_delivery = total_delivery / total_orders

    print("{:<20} {:>10} {:>14.2f}% {:>19.2f}".format(
        city,
        total_orders,
        compliance_pct,
        avg_delivery
    ))

for city in sorted(city_groups):
    city_orders = city_groups[city]

    total_orders = len(city_orders)
    compliant_orders = 0
    total_delivery = 0

    for order in city_orders:
        if order["within_10_min"] == 1:
            compliant_orders += 1

        total_delivery += order["delivery_minutes"]

    compliance_pct = (compliant_orders / total_orders) * 100
    avg_delivery = total_delivery / total_orders

    print("{:<20} {:>10} {:>14.2f}% {:>18.2f}".format(
        city,
        total_orders,
        compliance_pct,
        avg_delivery
    ))

print("\n========== C2 - HOUR-WISE COMPLIANCE ANALYSIS ==========")

print("{:<12} {:<12} {:<18} {:<22}".format(
    "order_hour",
    "orders",
    "compliance_pct",
    "avg_delivery_minutes"
))

for hour in sorted(hour_groups):
    group = hour_groups[hour]

    total_orders = len(group)

    compliant_orders = sum(
         1 for order in group
    if order["within_1"] == 1
)
    

    compliance_pct = (compliant_orders / total_orders) * 100

    avg_delivery = sum(
        order["delivery_minutes"] for order in group
    ) / total_orders

    print("{:<12} {:<12} {:<18.2f} {:<22.2f}".format(
        hour,
        total_orders,
        compliance_pct,
        avg_delivery
        
    ))
    


# C3 - Cluster-wise Compliance Analysis
# C3 - Cluster-wise Analysis

cluster_groups = {}

for order in orders:
    cluster = store_id_to_cluster[order["store_id"]]

    if cluster not in cluster_groups:
        cluster_groups[cluster] = []

    cluster_groups[cluster].append(order)

# Calculate cluster-wise statistics

for cluster, cluster_orders in cluster_groups.items():

    total_orders = len(cluster_orders)

    print(cluster, total_orders)





# Fetch categories from database
cursor.execute("SELECT category_id, category_name FROM categories")

categories = cursor.fetchall()




# C4 - Category-wise Compliance Analysis

category_lookup = {
    c["category_id"]: c["category_name"]
    for c in categories
}

category_groups = {}

for order in orders:
    category_id = order["category_id"]
    category_name = category_lookup[category_id]

    if category_name not in category_groups:
        category_groups[category_name] = []

    category_groups[category_name].append(order)

category_stats = []

for category, category_orders in category_groups.items():
    total_orders = len(category_orders)

    compliance_pct = (
        sum(o["within_10_min"] for o in category_orders)
        / total_orders
    ) * 100

    avg_delivery = (
        sum(o["delivery_minutes"] for o in category_orders)
        / total_orders
    )

    category_stats.append((
        category,
        total_orders,
        compliance_pct,
        avg_delivery
    ))

# Sort by compliance ascending
category_stats.sort(key=lambda x: x[2])

print("\n========== C4 - CATEGORY-WISE COMPLIANCE ==========")

print("{:<20} {:>10} {:>18} {:>24}".format(
    "category_name",
    "orders",
    "compliance_pct",
    "avg_delivery_minutes"
))

for row in category_stats:
    print("{:<20} {:>10} {:>17.2f}% {:>24.2f}".format(
        row[0],
        row[1],
        row[2],
        row[3]
    ))
    
 
 
 
 
# C5: Three Bottleneck Patterns

cell_groups = {}

for order in orders:
    store_id = order["store_id"]
    cluster = store_id_to_cluster[store_id]
    day_part = order["day_part"]

    key = (cluster, day_part)

    if key not in cell_groups:
        cell_groups[key] = []

    cell_groups[key].append(order)

cell_results = []

for key, cell_orders in cell_groups.items():

    total_orders = len(cell_orders)

    if total_orders < 100:
        continue

    compliant_orders = sum(
        order["within_10_min"]
        for order in cell_orders
    )

    compliance_pct = (
        100 * compliant_orders / total_orders
    )

    cell_results.append({
        "cluster_name": key[0],
        "day_part": key[1],
        "orders": total_orders,
        "compliance_pct": round(compliance_pct, 2)
    })

cell_results.sort(
    key=lambda x: x["compliance_pct"]
)



# Select top three bottleneck patterns
top_three = cell_results[:3]

print("\n========== C5: THREE BOTTLENECK PATTERNS ==========")

for rank, cell in enumerate(top_three, start=1):
    print(
        rank,
        cell["cluster_name"],
        cell["day_part"],
        "Orders:", cell["orders"],
        "Compliance:", cell["compliance_pct"]
    )
    

# Store the three bottleneck patterns
bottleneck_patterns = {
    
    (item["cluster_name"], item["day_part"])
    for item in top_three
    
}  

# Select top three bottleneck patterns
top_three = cell_results[:3]

print("\n========== C5: THREE BOTTLENECK PATTERNS ==========")

for rank, cell in enumerate(top_three, start=1):
    print(
        rank,
        cell["cluster_name"],
        cell["day_part"],
        "Orders:", cell["orders"],
        "Compliance:", cell["compliance_pct"]
    )

# Store the three bottleneck patterns
bottleneck_patterns = {
    (item["cluster_name"], item["day_part"])
    for item in top_three
}
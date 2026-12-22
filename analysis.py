 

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
      compliant = sum(
    1 for order in cell_orders
    if order["within_10_min"] == 1
)

compliant = 0

for order in cell_orders:
    if order["within_10_min"] == 1:
        compliant += 1

compliance = (compliant / count) * 100

print("{:<20} {:<15} {:>10} {:>14}%".format(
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
        break  
        
    if order["within_10_min"] == 0:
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
    SELECT
     order_id,
        store_id,
        category_id,
        order_week,
        order_hour,
        day_part,
        pick_minutes,
        ride_minutes,
        delivery_minutes,
        within_10_min,
        order_value_inr
    FROM orders
""")

orders = cursor.fetchall()

print("Total orders:", len(orders))

# Close connection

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
# Overall picking and riding averages

all_pick_mean = sum(
    order["pick_minutes"] for order in orders
) / len(orders)

all_ride_mean = sum(
    order["ride_minutes"] for order in orders
) / len(orders)



# Calculate overall average picking and riding times
print("Available columns:", orders[0].keys())
print("Sample order:", orders[0])
all_ride_mean = sum(
    order["ride_minutes"] for order in orders
) / len(orders)

# Group orders by cluster and day part
bottleneck_cells = {}

for order in orders:
    store_id = order["store_id"]

    cluster_id = store_id_to_cluster[store_id]
    

    day_part = order["day_part"]

    cell = (cluster_name, day_part)

    if cell not in bottleneck_cells:
        bottleneck_cells[cell] = []

    bottleneck_cells[cell].append(order)


print("\n" + "=" * 110)
print("BOTTLENECK PATTERN ANALYSIS")
print("=" * 110)

# Analyse every bottleneck cell
for cell in sorted(bottleneck_cells):

    cell_orders = bottleneck_cells[cell]
    cell_count = len(cell_orders)

    # Calculate cell compliance
    compliant = sum(
        order["within_10_min"] for order in cell_orders
    )

    cell_compliance = (compliant / cell_count) * 100

    # Calculate picking and riding averages
    pick_mean = sum(
        order["pick_minutes"] for order in cell_orders
    ) / cell_count

    ride_mean = sum(
        order["ride_minutes"] for order in cell_orders
    ) / cell_count

    # Calculate excess over overall averages
    pick_excess = pick_mean - all_pick_mean
    ride_excess = ride_mean - all_ride_mean

    # Identify slow stage
    if pick_excess >= 0.5 and pick_excess > ride_excess:
        stage = "picking"

    elif ride_excess >= 0.5 and ride_excess > pick_excess:
        stage = "riding"

    else:
        stage = "neither"

    print("\n" + "-" * 110)
    print("Cell:", cell)
    print("Total orders:", cell_count)
    print("Cell compliance: {:.2f}%".format(cell_compliance))

    print("\nStage Analysis")
    print("Mean pick minutes: {:.2f}".format(pick_mean))
    print("Mean ride minutes: {:.2f}".format(ride_mean))
    print("Pick excess: {:.2f}".format(pick_excess))
    print("Ride excess: {:.2f}".format(ride_excess))
    print("Slow stage:", stage)

    # Group orders by category within this cell
    category_groups = {}

    for order in cell_orders:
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

    for category_name in sorted(category_groups):

        category_orders = category_groups[category_name]
        category_count = len(category_orders)

        # Only categories with at least 20 orders
        if category_count >= 20:

            category_compliant = sum(
                order["within_10_min"]
                for order in category_orders
            )

            category_compliance = (
                category_compliant / category_count
            ) * 100

            gap = cell_compliance - category_compliance

            print("{:<25} {:>12} {:>15.2f}% {:>15.2f}".format(
                category_name,
                category_count,
                category_compliance,
                gap
            ))

            # Category is a driver if gap >= 20 percentage points
            if gap >= 20:
                category_drivers.append(
                    (category_name, category_orders)
                )

    # Print category-driven result
    if len(category_drivers) > 0:

        print("\ncategory-driven: yes")

        for category_name, category_orders in category_drivers:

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

    else:
        print("\ncategory-driven: no")


print("\n" + "=" * 110)
print("BOTTLENECK ANALYSIS COMPLETED")
print("=" * 110)



# 
# CITY-WISE COMPLIANCE DECLINE:
# ALL ORDERS vs OUTSIDE TOP 3 BOTTLENECK PATTERNS
# 

# Three bottleneck patterns identified earlier.
# top_three contains ((cluster_name, day_part), compliance)
bottleneck_patterns = {
    item[0] for item in top_three
}

# Store ID to city mapping
cursor.execute("""
    SELECT
        ds.store_id,
        c.city,
        c.cluster_name
    FROM dark_stores ds
    JOIN clusters c
        ON ds.cluster_id = c.cluster_id
""")

store_id_to_city = {}
store_id_to_cluster = {}

for row in cursor.fetchall():
    store_id_to_city[row["store_id"]] = row["city"]
    store_id_to_cluster[row["store_id"]] = row["cluster_name"]

# Group orders city-wise
city_orders = {}

for order in orders:
    city = store_id_to_city[order["store_id"]]

    if city not in city_orders:
        city_orders[city] = []

    city_orders[city].append(order)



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


print("\n" + "=" * 110)
print("CITY-WISE COMPLIANCE DECLINE ANALYSIS")
print("=" * 110)

print("{:<18} {:<22} {:>10} {:>12} {:>10}".format(
    "City",
    "Order Group",
    "Orders",
    "Compliance",
    "Fall"
))



print("-" * 110)

for city in sorted(city_orders):

    all_orders = city_orders[city]


early_all = [
    o for o in all_orders
    if o["order_week"] in (1, 2)
]

late_all = [
    o for o in all_orders
    if o["order_week"] in (7, 8)


]



# C1 - City-wise Compliance Analysis

city_groups = {}
# C1 - City-wise Compliance Analysis

city_groups = {}
city = store_id_to_city[order["store_id"]]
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
    
    
    
    
    
    
 
# C1 - City-wise Analysis

city_groups = {}

for order in orders:
    city = store_id_to_city[order["store_id"]]

    if city not in city_groups:
        city_groups[city] = []

    city_groups[city].append(order)


print("\n========== C1: CITY-WISE ANALYSIS ==========")
print("\n========== CHECK DATA ==========")
print("Total orders:", len(orders))
print("City mapping count:", len(store_id_to_city))
print("City groups:", {
    city: len(city_orders)
    for city, city_orders in city_groups.items()
})

print("{:<20} {:>10} {:>18} {:>22}".format(
    "city",
    "orders",
    "compliance_pct",
    "avg_delivery_minutes"
))
hour_groups = {}

for order in orders:
    hour = order["order_hour"]

    if hour not in hour_groups:
        hour_groups[hour] = []

    hour_groups[hour].append(order)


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
    if order["within_10_min"] == 1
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

cluster_groups = {}

for order in orders:
    cluster = store_id_to_cluster[order["store_id"]]

    if cluster not in cluster_groups:
        cluster_groups[cluster] = {
            "city": store_id_to_city[order["store_id"]],
            "orders": 0,
            "compliant": 0,
            "delivery_total": 0
        }

    cluster_groups[cluster]["orders"] += 1
    cluster_groups[cluster]["compliant"] += order["within_10_min"]
    cluster_groups[cluster]["delivery_total"] += order["delivery_minutes"]

print("\nC3 - Cluster-wise Compliance Analysis")

print("{:<20} {:<15} {:>8} {:>15} {:>20}".format(
    "Cluster", "City", "Orders", "Compliance %", "Avg Delivery"
))

cluster_results = []

for cluster, data in cluster_groups.items():
    orders_count = data["orders"]

    compliance_pct = (
        data["compliant"] / orders_count
    ) * 100

    avg_delivery = (
        data["delivery_total"] / orders_count
    )

    cluster_results.append((
        cluster,
        data["city"],
        orders_count,
        compliance_pct,
        avg_delivery
    ))

cluster_results.sort(key=lambda x: x[3])

for row in cluster_results:
    print("{:<20} {:<15} {:>8} {:>14.2f}% {:>18.2f}".format(
        row[0], row[1], row[2], row[3], row[4]
    ))


# C4 - Category-wise Compliance Analysis

category_groups = {}

for order in orders:
    category_id = order["category_id"]
    category_name = next(
        c["category_name"]
        for c in categories
        if c["category_id"] == category_id
    )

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
        row[0], row[1], row[2], row[3]
    ))
<<<<<<< HEAD
 store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup) 
{
    1: ("Store A", "Cluster A", "Hyderabad"),
    2: ("Store B", "Cluster B", "Warangal")
}
category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("Category Lookup:")
print(category_lookup)
{
    1: "Fruits",
    2: "Vegetables"
}order_store_

for order in orders:
    order_store_ids.add(order["store_id"])

print("Stores with Orders:")
print(order_store_ids)

print("Stores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )
 print("Total Number of Orders:", len(orders))
 
  
# 1. Store Lookup Dictionary

store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup)


# 2. Category Lookup Dictionary

category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("\nCategory Lookup:")
print(category_lookup)


# 3. Set of Store IDs appearing in Orders

order_store_ids = set()

for order in orders:
    order_store_ids.add(order["store_id"])

print("\nStore IDs with Orders:")
print(order_store_ids)


# 4. Find Stores with No Orders

print("\nStores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )


# 5. Total Number of Orders

print("\nTotal Number of Orders:", len(orders))
  
# 1. Store Lookup Dictionary

store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup)


# 2. Category Lookup Dictionary

category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("\nCategory Lookup:")
print(category_lookup)


# 3. Set of Store IDs appearing in Orders

order_store_ids = set()

for order in orders:
    order_store_ids.add(order["store_id"])

print("\nStore IDs with Orders:")
print(order_store_ids)


# 4. Find Stores with No Orders

print("\nStores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )


# 5. Total Number of Orders

print("\nTotal Number of Orders:", len(orders))
  
# 1. Store Lookup Dictionary

store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup)


# 2. Category Lookup Dictionary

category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("\nCategory Lookup:")
print(category_lookup)


# 3. Set of Store IDs appearing in Orders

order_store_ids = set()

for order in orders:
    order_store_ids.add(order["store_id"])

print("\nStore IDs with Orders:")
print(order_store_ids)


# 4. Find Stores with No Orders

print("\nStores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )


# 5. Total Number of Orders

print("\nTotal Number of Ord# Store Lookup Dictionary

store_lookup = {}

for store_id, group in orders.groupby("store_id"):
    store_lookup[store_id] = len(group)

# 1. Lookup by Category
print("Lookup by Category")

# 2. Store IDs with Orders
print("Lookup Store IDs with Orders")
print(list(store_lookup.keys()))

# 3. Store with Number of Orders
print("Store with Number of Orders")
for store_id, count in store_lookup.items():
    print(store_id, count)

# 4. Total Number of Orders
total_orders = sum(store_lookup.values())

print("Total Number of Orders:", total_orders)ers:", len(orders))
  
=======
 store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup) 
{
    1: ("Store A", "Cluster A", "Hyderabad"),
    2: ("Store B", "Cluster B", "Warangal")
}
category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("Category Lookup:")
print(category_lookup)
{
    1: "Fruits",
    2: "Vegetables"
}order_store_

for order in orders:
    order_store_ids.add(order["store_id"])

print("Stores with Orders:")
print(order_store_ids)

print("Stores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )
 print("Total Number of Orders:", len(orders))
 
  
# 1. Store Lookup Dictionary

store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup)


# 2. Category Lookup Dictionary

category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("\nCategory Lookup:")
print(category_lookup)


# 3. Set of Store IDs appearing in Orders

order_store_ids = set()

for order in orders:
    order_store_ids.add(order["store_id"])

print("\nStore IDs with Orders:")
print(order_store_ids)


# 4. Find Stores with No Orders

print("\nStores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )


# 5. Total Number of Orders

print("\nTotal Number of Orders:", len(orders))
  
# 1. Store Lookup Dictionary

store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup)


# 2. Category Lookup Dictionary

category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("\nCategory Lookup:")
print(category_lookup)


# 3. Set of Store IDs appearing in Orders

order_store_ids = set()

for order in orders:
    order_store_ids.add(order["store_id"])

print("\nStore IDs with Orders:")
print(order_store_ids)


# 4. Find Stores with No Orders

print("\nStores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )


# 5. Total Number of Orders

print("\nTotal Number of Orders:", len(orders))
  
# 1. Store Lookup Dictionary

store_lookup = {}

for store in STORES:
    store_lookup[store["store_id"]] = (
        store["store_name"],
        store["cluster_name"],
        store["city"]
    )

print("Store Lookup:")
print(store_lookup)


# 2. Category Lookup Dictionary

category_lookup = {}

for category in CATEGORIES:
    category_lookup[category["category_id"]] = category["category_name"]

print("\nCategory Lookup:")
print(category_lookup)


# 3. Set of Store IDs appearing in Orders

order_store_ids = set()

for order in orders:
    order_store_ids.add(order["store_id"])

print("\nStore IDs with Orders:")
print(order_store_ids)


# 4. Find Stores with No Orders

print("\nStores with No Orders:")

for store in STORES:
    if store["store_id"] not in order_store_ids:
        print(
            store["store_id"],
            store["store_name"],
            store["cluster_name"],
            store["city"]
        )


# 5. Total Number of Orders

print("\nTotal Number of Ord# Store Lookup Dictionary

store_lookup = {}

for store_id, group in orders.groupby("store_id"):
    store_lookup[store_id] = len(group)

# 1. Lookup by Category
print("Lookup by Category")

# 2. Store IDs with Orders
print("Lookup Store IDs with Orders")
print(list(store_lookup.keys()))

# 3. Store with Number of Orders
print("Store with Number of Orders")
for store_id, count in store_lookup.items():
    print(store_id, count)

# 4. Total Number of Orders
total_orders = sum(store_lookup.values())

print("Total Number of Orders:", total_orders)ers:", len(orders))
  
>>>>>>> e0b61eb4d97a586fa3497128c58e6cf12095dc50

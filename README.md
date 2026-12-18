
## Part C: Data Validation Results

### 1. Table Row Counts

| Table Name | Total Records |
|------------|--------------:|
| clusters | 8 |
| dark_stores | 17 |
| categories | 6 |
| orders | 4947 |

### 2. Orders Summary

| Metric | Total |
|--------|------:|
| Total Delivery Minutes | 45822 |
| Total Order Value (INR) | 1826582 |

### 3. Validation Status
All four tables were successfully populated and the row counts and aggregate values match the expected results

Task A4a. Orders with missing stores
SELECT COUNT(*) AS missing_store_orders
FROM orders AS o
LEFT JOIN dark_stores AS ds
    ON o.store_id = ds.store_id
WHERE ds.store_id IS NULL;
Result-
missing_stores_orders

A4b. Order count for every store
SELECT
    dark_stores.store_id,
    dark_stores.store_name,
    COUNT(orders.order_id) AS order_count
FROM dark_stores
LEFT JOIN orders
    ON dark_stores.store_id = orders.store_id
GROUP BY
    dark_stores.store_id,
    dark_stores.store_name
ORDER BY order_count ASC;
Result:
Zero-order store: Mention the store name returned with order_count = 0.

A4c. Comparing COUNT(*) with COUNT(orders.order_id)
SELECT
    dark_stores.store_id,
    dark_stores.store_name,
    COUNT(*) AS order_count
FROM dark_stores
LEFT JOIN orders
    ON dark_stores.store_id = orders.store_id
GROUP BY
    dark_stores.store_id,
    dark_stores.store_name
ORDER BY order_count ASC;
Result:

COUNT(*) counts every row returned by the LEFT JOIN, including the row created for a store with no matching order, so the zero-order store shows a count of 1 instead of 0. COUNT(orders.order_id) ignores NULL values and therefore correctly counts only actual matching orders.

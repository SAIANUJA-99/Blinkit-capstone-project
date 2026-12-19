TASK - 4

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


TASK - 5

START TRANSACTION;

SELECT COUNT(*) AS store_16_week_8_orders
FROM orders
WHERE store_id = 16
AND week = 8;

DELETE FROM orders
WHERE store_id = 16
AND week = 8;

SELECT COUNT(*) AS orders_after_delete
FROM orders;

ROLLBACK;

SELECT COUNT(*) AS orders_after_rollback
FROM orders;

Results:

1. Orders for Store 16 in Week 8: [33]
2. Total orders after DELETE: [4914]
3. Total orders after ROLLBACK: [4914]












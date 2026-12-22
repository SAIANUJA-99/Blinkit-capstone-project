
USE blinkit_ops;

-- A4a: Find dark stores with no orders
SELECT
    ds.store_id,
    ds.store_name
FROM dark_stores ds
LEFT JOIN orders o
    ON ds.store_id = o.store_id
WHERE o.order_id IS NULL;


-- A4b: Count orders for each store
SELECT
    ds.store_id,
    ds.store_name,
    COUNT(o.order_id) AS order_count
FROM dark_stores ds
LEFT JOIN orders o
    ON ds.store_id = o.store_id
GROUP BY ds.store_id, ds.store_name
ORDER BY ds.store_id;


-- A4c: Compare COUNT(*) with COUNT(order_id)
SELECT
    ds.store_id,
    ds.store_name,
    COUNT(*) AS count_star,
    COUNT(o.order_id) AS count_order_id
FROM dark_stores ds
LEFT JOIN orders o
    ON ds.store_id = o.store_id
GROUP BY ds.store_id, ds.store_name
ORDER BY ds.store_id;


-- A5: Transaction and rollback demonstration
START TRANSACTION;

SELECT COUNT(*) AS before_delete
FROM orders
WHERE store_id = 16 AND order_week = 8;

DELETE FROM orders
WHERE store_id = 16 AND order_week = 8;

SELECT COUNT(*) AS total_after_delete
FROM orders;

ROLLBACK;

SELECT COUNT(*) AS total_after_rollback
FROM orders;

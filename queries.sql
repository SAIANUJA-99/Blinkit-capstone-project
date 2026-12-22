
-- C5: Three Bottleneck Patterns

WITH cell_compliance AS (
    SELECT
        c.cluster_name,
        o.day_part,
        COUNT(*) AS orders,
        ROUND(AVG(o.within_10_min) * 100, 2) AS compliance_pct
    FROM orders o
    JOIN dark_stores ds
        ON o.store_id = ds.store_id
    JOIN clusters c
        ON ds.cluster_id = c.cluster_id
    GROUP BY
        c.cluster_name,
        o.day_part
    HAVING COUNT(*) >= 100
),
ranked_cells AS (
    SELECT
        cluster_name,
        day_part,
        orders,
        compliance_pct,
        RANK() OVER (
            ORDER BY compliance_pct ASC
        ) AS rnk
    FROM cell_compliance
)
SELECT
    cluster_name,
    day_part,
    orders,
    compliance_pct,
    rnk
FROM ranked_cells
WHERE rnk <= 3
ORDER BY rnk;

-- C6: Worst Cluster in Each City

WITH cluster_compliance AS (
    SELECT
        c.city,
        c.cluster_name,
        COUNT(o.order_id) AS orders,
        ROUND(AVG(o.within_10_min) * 100, 2) AS compliance_pct
    FROM orders o
    JOIN dark_stores s
        ON o.store_id = s.store_id
    JOIN clusters c
        ON s.cluster_id = c.cluster_id
    GROUP BY
        c.city,
        c.cluster_name
),
ranked_clusters AS (
    SELECT
        city,
        cluster_name,
        orders,
        compliance_pct,
        RANK() OVER (
            PARTITION BY city
            ORDER BY compliance_pct ASC
        ) AS cluster_rank
    FROM cluster_compliance
)
SELECT
    city,
    cluster_name,
    orders,
    compliance_pct
FROM ranked_clusters
WHERE cluster_rank = 1
ORDER BY city;

-- C7 - Stores More Than 20 Percentage Points Below Network Compliance

WITH store_compliance AS (
    SELECT
        ds.store_id,
        ds.store_name,
        COUNT(o.order_id) AS orders,
        ROUND(AVG(o.within_10_min) * 100, 2) AS compliance_pct
    FROM dark_stores ds
    JOIN orders o
        ON ds.store_id = o.store_id
    GROUP BY ds.store_id, ds.store_name
)

SELECT
    store_id,
    store_name,
    orders,
    compliance_pct
FROM store_compliance
WHERE compliance_pct < (
    SELECT AVG(within_10_min) * 100 - 20
    FROM orders
)
ORDER BY compliance_pct ASC;



-- C8: Weekly Trend

SELECT
    c.city,
    o.order_week,
    COUNT(*) AS orders,
    ROUND(
        100.0 * SUM(o.within_10_min) / COUNT(*),
        2
    ) AS compliance_pct
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
GROUP BY
    c.city,
    o.order_week
ORDER BY
    c.city,
    o.order_week;



    -- C9 - Late Orders by Cluster and Day Part

SELECT
    c.cluster_name,
    o.day_part,
    COUNT(*) AS late_orders,
    SUM(o.order_value_inr) AS late_order_value_inr
FROM orders o
JOIN dark_stores ds
    ON o.store_id = ds.store_id
JOIN clusters c
    ON ds.cluster_id = c.cluster_id
WHERE o.within_10_min = 0
GROUP BY c.cluster_name, o.day_part
ORDER BY late_orders DESC
LIMIT 3;


-- C10(a) - Total Late Orders

SELECT COUNT(*) AS total_late_orders
FROM orders
WHERE within_10_min = 0;


-- (b) Composite Index on store_id and order_hour

CREATE INDEX idx_orders_store_hour
ON orders (store_id, order_hour);

-- Verify the composite index
SHOW INDEX FROM orders;

-- (b) Create composite index
CREATE INDEX idx_orders_store_hour
ON orders (store_id, order_hour);

-- Verify index
SHOW INDEX FROM orders;
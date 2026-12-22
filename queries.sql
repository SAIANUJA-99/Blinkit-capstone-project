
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


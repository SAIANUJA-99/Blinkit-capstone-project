
### Reusable Statistics Function

**Function:** `segment_stats(rows)`

**Results for all orders:**

- Total orders: 4914
- Compliance percentage: 76.67887667887669%
- Mean delivery: 9.25966625966626 minutes
- Standard deviation: 2.083945739180225
- Mode: 9 minutes
- Compliance flag disagreements: 0


### Reusable Statistics Function

**Function:** `segment_stats(rows)`

**Results for all orders:**

- Total orders: 4914
- Compliance percentage: 76.67887667887669%
- Mean delivery: 9.25966625966626 minutes
- Standard deviation: 2.083945739180225
- Mode: 9 minutes
- Compliance flag disagreements: 0


**Conclusion:** The computed compliance flags match the stored `within_10_min` flags for all orders.





## C10(a) – Index Selectivity Analysis

**Total rows in orders:** 4947

| Column | Distinct Values | Selectivity |
|---|---:|---:|
| order_id | 4947 | 1.0000 |
| store_id | 16 | 0.0032 |
| category_id | 6 | 0.0012 |
| order_hour | 18 | 0.0036 |
| day_part | 4 | 0.0008 |

**Index Selection Reasoning:**

1. Among store_id, category_id, order_hour and day_part, day_part has the lowest selectivity at 0.0008, making it a poor choice for a standalone index.
2. A low-selectivity column is a poor standalone index because it does not filter out enough rows to make index lookups particularly efficient.
3. Both store_id and order_hour also have low selectivity, so the composite index in C10(b) is justified by their combined use in filters rather than by either column alone.




### C10(c) - Query Efficiency Analysis

Assuming the composite index is created on `(store_id, order_hour)`:

1. **Query:** `SELECT * FROM orders WHERE store_id = 5;`

   **Efficient:** Yes. The index can efficiently serve this query because `store_id` is the leftmost (first) column in the composite index. MySQL can use the index to find all orders belonging to store 5.

2. **Query:** `SELECT * FROM orders WHERE store_id = 5 AND order_hour = 19;`

   **Efficient:** Yes. Both columns are included in the composite index, so MySQL can use both `store_id` and `order_hour` to locate matching records efficiently.

3. **Query:** `SELECT * FROM orders WHERE order_hour = 19;`

   **Efficient:** No. The query filters only on `order_hour`, which is the second column in the composite index. Since the leftmost column (`store_id`) is not specified, MySQL generally cannot use the composite index for an efficient lookup on `order_hour` alone.

**Conclusion:** A composite index on `(store_id, order_hour)` efficiently supports queries filtering by `store_id` alone or by both columns together. However, it is not efficient for queries filtering only by `order_hour` because of the leftmost-prefix rule.



### Hypothesis Test 1 — Evening Delivery Bottleneck

- **Hypothesis:** Evening deliveries in the Andheri-Bandra West cluster have lower delivery compliance compared with other cluster and day-part segments.
- **Test:** C5 — Three Bottleneck Patterns Analysis (`queries.sql`).
- **Numbers:** 294 orders; compliance rate = 9.18%. This was the lowest compliance among the three reported bottleneck patterns.
- **Verdict:** **Confirmed**.

**Interpretation:** Evening deliveries in the Andheri-Bandra West cluster show poor delivery compliance, indicating a need for better rider allocation and operational capacity during evening peak hours.


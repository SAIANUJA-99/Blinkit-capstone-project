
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







## Condition Evaluation Order
Always evaluate conditions in the specified sequence: Condition 1 → Condition 2 → Condition 3. Select the hotel associated with the **first true** condition. If all are false, use the default option.

## Condition-to-Hotel Mapping
Each condition (and the default) maps to a unique hotel. Use the following associations:
- Condition 1 → Songting Hotel
- Condition 2 → Yunbo Hotel
- Condition 3 → Hechuan Hotel
- Default → Qinglan Hotel

## Transport Mode Classification
Condition b is **true** only for trains (high-speed or conventional passenger trains). Flights, buses, cars, or taxis are **false** for condition b.

## Arrival Time Cutoff Rule
For condition d: Arrival time is **false** if before 22:00 on the check-in date (e.g., 21:59). It is **true** if at or after 22:00 (e.g., 22:00 exactly or 00:20 next day).



## Condition Evaluation Order
Evaluate conditions in strict sequence: a → b → c → d. Use the first true condition encountered. If all false, apply default (d).

## Arrival Time Rule
For condition d, arrival at 22:00 or later on check-in date (including 00:20 next day) is considered true.

## Condition to Hotel Mapping
Map condition a (meeting <09:00) to Songting Hotel, b (train arrival) to Yunbo Hotel, c (3+ nights) to Hechuan Hotel, and d (arrival ≥22:00) to Qinglan Hotel.

## Priority Conditions
1. Verify first visit status (e=true) and three-night stay (c=true) → select Yunbo Hotel
2. Confirm meeting starts before 09:00 (a=true) → select Songting Hotel



## Condition Evaluation Order
1. Check if meeting starts strictly before 09:00 (a) - select hotel for this condition if true
2. If a is false, check if lead guest's final intercity leg is train (b) - select hotel for this condition if true
3. If b is false, check if booking covers ≥3 nights (c) - select hotel for this condition if true
4. If all false, use default hotel (Qinglan Hotel)

## Condition-Hotel Mapping
- Condition a (meeting <09:00): Songting Hotel
- Condition b (train arrival): Yunbo Hotel
- Condition c (≥3 nights): Hechuan Hotel
- Default: Qinglan Hotel

## Time Threshold Rules
- For arrival time (d): 22:00 is the cutoff. Any arrival at or after 22:00 (including 22:00) is true.
- For meeting time (a): 09:00 is the cutoff. Any meeting starting strictly before 09:00 (e.g., 08:59) is true.

## Condition Evaluation Rule
Always evaluate conditions in the specified order and select the first true condition. If all conditions are false, use the default option as defined.

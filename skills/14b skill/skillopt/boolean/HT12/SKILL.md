

## Condition Evaluation Order
Always evaluate conditions in the specified sequence: a → c → d → default. Use the first true condition to determine the hotel selection.

## Arrival Time Cutoff Rule
For condition d: arrivals at or after 22:00 on the check-in date (including 00:20 the following day) are **true**. Arrivals before 22:00 are **false**.

## Meeting Time Rule
For condition a: meetings starting strictly before 09:00 (e.g., 08:59) are **true**. Meetings at 09:00 or later are **false**.

## Hotel Mapping Rules
Each condition maps to a unique hotel: a→Songting, b→Yunbo, d→Hechuan, default→Qinglan. Verify this mapping matches the task's condition-to-hotel assignments.

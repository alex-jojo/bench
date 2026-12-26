

## Condition Evaluation Order
Always evaluate conditions in this strict sequence: a → b → c → default. Use the first condition that evaluates to true.

## Time Comparison Rules
For condition a: A meeting starts strictly before 09:00 on the morning after check-in. 08:59 is true, 09:00 and later are false.
For condition d: Arrival at or after 22:00 on check-in date is true (e.g., 22:00 or 00:20 next day). Before 22:00 (e.g., 19:30, 21:59) is false.

## Transport Mode Classification
For condition b: only trains (including high-speed and conventional passenger trains) count as intercity legs. Flights, buses, taxis, and cars are local transfers and do not satisfy b.

## Night Count Interpretation
For condition c: 'three consecutive nights' requires exactly three nights booked. Two nights (even if consecutive) do not satisfy c.

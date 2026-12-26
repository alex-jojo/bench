name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
1. Evaluate conditions in this priority order: a → b → c → d. Use the first true condition to select the corresponding hotel.
2. If no conditions are true, use the default hotel (Songting Hotel).

## Company Evidence
- If condition b (train intercity leg) is true, select Yunbo Hotel regardless of other conditions.
- If condition a (meeting before 09:00) is true, select Qinglan Hotel.
- If condition c (three consecutive nights) is true, select Hechuan Hotel.
- If condition d (arrival after 22:00) is true, select Yunbo Hotel.

## References
- Always verify intercity leg type (b) before applying other conditions.
- The default (Songting Hotel) is only used when all conditions a-d are false.
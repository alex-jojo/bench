---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → d → e → f.
2. For each condition, check if the stated fact is true. Use the first true condition's mapping.
3. If all conditions are false, use the default ('Qinglan Hotel').
4. Apply the six facts (a, b, c, d, e, f) to the trip details as described.

Condition syntax examples: X AND (Y OR Z), or X OR (Y AND Z).

## Company Evidence
Use the observations recorded for this company to guide the choice.

Use the six facts to determine which condition applies:
- **a**: Meeting starts before 09:00 on the morning after check-in (08:59 is true, 09:00 and 09:10 are false).
- **b**: Final intercity leg is a train (not coach, flight, or car).
- **c**: Booking covers at least 3 consecutive nights.
- **d**: Arrival at or after 22:00 on check-in date (arrival before 22:00 is false).
- **e**: This is the lead guest's first visit to the destination city.
- **f**: At least 2 people are on the trip (including the lead guest).

## References
Consult a linked note when its description applies to the trip.

name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Priority Rules
1. Evaluate conditions in order: a → b → c. Select the first true condition's associated hotel.
2. If condition a (meeting before 09:00) is true, prioritize its linked hotel over other conditions.
3. Condition c (three consecutive nights) maps to Yunbo Hotel only if no higher-priority conditions are true.
4. Default to Qinglan Hotel only when a, b, c are all false. When default is triggered, prioritize d (arrival time) > e (first visit) > f (group size) for final selection.
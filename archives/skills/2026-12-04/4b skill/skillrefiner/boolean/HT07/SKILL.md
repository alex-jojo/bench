name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Condition Hierarchy
1. Check condition a (meeting before 09:00 on day after check-in) first. If true, select Songting Hotel.
2. If a is false, check condition b (train arrival) next. If true, select Qinglan Hotel.
3. If b is false, check condition c (three consecutive nights). If true, select Yunbo Hotel.
4. If c is false, check condition d (arrival after 22:00). If true, select Hechuan Hotel.
5. If all above are false, use default: Qinglan Hotel.

### Guardrails
- When multiple conditions are true, prioritize the first in the hierarchy.
- Condition a only maps to Songting Hotel when no higher priority condition is met.
- Condition c (three nights) always maps to Yunbo Hotel unless overridden by d (arrival timing).
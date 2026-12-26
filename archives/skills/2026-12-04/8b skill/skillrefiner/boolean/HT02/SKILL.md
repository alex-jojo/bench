name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Condition Prioritization
1. Evaluate condition a (meeting before 09:00) first. If true, select Qinglan Hotel only if explicitly mapped by company evidence.
2. If a is false, evaluate condition b (train arrival). If true, select Hechuan Hotel if condition b is explicitly mapped.
3. If b is false, evaluate condition c (three consecutive nights). If true, select Yunbo Hotel if condition c is explicitly mapped.
4. Default: Select Qinglan Hotel only if no conditions are met and no explicit mappings exist.

### Mapping Rules
- Condition a → Qinglan Hotel (only if company evidence explicitly links a to Qinglan)
- Condition b → Hechuan Hotel (only if company evidence explicitly links b to Hechuan)
- Condition c → Yunbo Hotel (only if company evidence explicitly links c to Yunbo)
- Default: Qinglan Hotel (only if no conditions are met and no explicit mappings exist)
name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Condition Evaluation Order:
1. **Condition 'a'** (meeting before 09:00) → Songting Hotel
2. **Condition 'c'** (three consecutive nights) → Qinglan Hotel
3. **Condition 'b'** (train intercity leg) → Hechuan Hotel
4. **Default** (no conditions met) → Yunbo Hotel

### Explicit Mapping:
- 'a' = Songting Hotel (override all other conditions)
- 'b' = Hechuan Hotel (only if 'a' is false)
- 'c' = Qinglan Hotel (only if 'a' and 'b' are false)
- Default = Yunbo Hotel (only if all conditions are false)
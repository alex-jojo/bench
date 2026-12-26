---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
### Ordered Conditions
1. **Condition A**: If (a AND NOT f) → Hechuan Hotel
   - a: Meeting starts before 09:00
   - f: Only the lead guest is traveling
2. **Condition B**: If (a AND f) → Qinglan Hotel
   - a: Meeting starts before 09:00
   - f: At least two people on the trip
3. **Condition C**: If (b AND c AND d) → Hechuan Hotel
   - b: Train arrival (intercity leg)
   - c: Three consecutive nights
   - d: Arrival at or after 22:00 on check-in date

### Default
If none of the above conditions are true, select **Yunbo Hotel**.

## Key Observations
- HT08/H08: (a AND NOT f) → Hechuan Hotel
- HT08/H09: (a AND f) → Qinglan Hotel
- HT08/H13: (b AND c AND d) → Hechuan Hotel
- HT08/H12: c is true but d is false → Default (Yunbo Hotel) applies
- HT08/H20: b is true but c and d are false → Default (Yunbo Hotel) applies
- HT08/H10: (e AND c AND d) → Hechuan Hotel (Condition C overrides e)
- HT08/H06: c is true but a is false → Default (Yunbo Hotel) does not apply (Songting Hotel selected due to c)

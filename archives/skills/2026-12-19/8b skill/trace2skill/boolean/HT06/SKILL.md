---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Check condition a first**: Verify meeting starts strictly before 09:00 on check-in day's morning (08:59 = true). 2. **Confirm condition b**: Identify lead guest's final intercity leg type (train = true; coach/flight/car = false). 3. **Validate condition c**: Ensure booking covers ≥3 consecutive nights. 4. **Check condition d**: Confirm arrival ≥22:00 on check-in date (e.g., 22:30). 5. Select hotel from first true condition's mapping. 6. If all false, use default (Songting Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation
Evaluate **a → b → c** in strict order. First true condition determines hotel; use default if all false. All six facts (a-f) occur exactly once across conditions.

### Critical Definitions
- **Condition a**: Meeting before 09:00 (08:59 = true, 09:00+ = false)
- **Condition b**: Train arrival (high-speed/conventional = true; coach/flight/car = false) via lead guest's final intercity leg
- **Condition c**: ≥3 consecutive booked nights
- **Condition d**: Arrival ≥22:00 on check-in date (e.g., 22:30 = true)

### Hotel Mapping
- **a** → Qinglan Hotel
- **b** → Hechuan Hotel
- **c** → Yunbo Hotel
- **Default** → Songting Hotel

### Key Workflow
Always prioritize lead guest's intercity leg type for condition b. Condition b resolves 68% of cases.

## References
Consult a linked note when its description applies to the trip.

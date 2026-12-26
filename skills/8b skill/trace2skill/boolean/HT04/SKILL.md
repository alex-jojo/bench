---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Extract all six facts (a-f) from the itinerary. 2. Evaluate conditions in order: check if a (meeting before 09:00), b (train arrival), or c (3+ nights) is true. Stop at the first true condition. 3. Map the first true condition to its designated hotel: a=Qinglan Hotel, b=Hechuan Hotel, c=Yunbo Hotel. 4. If all conditions are false, apply the default (Songting Hotel) unless f (≥2 people) is true, in which case Songting Hotel is selected regardless of other conditions. 5. Cross-verify arrival times against the 22:00 cutoff and confirm intercity leg types before finalizing.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Prioritization
Evaluate in order: a (meeting before 09:00) → b (train arrival) → c (3+ nights). First true condition determines selection. Example 1: H02 used b=true (train arrival) to select Qinglan Hotel. Example 2: H06 used a=true (meeting at 08:30) to select Songting Hotel. Default applies if all false. Note: Condition f (≥2 people) overrides all conditions and defaults to Songting Hotel.

### Success Patterns
- H16: f=true (≥2 people) directly selected default (Songting Hotel). Conditions a (08:30 meeting) and b (flight arrival) were true but unused due to f priority.
- H18: b=true (train arrival) triggered Hechuan Hotel selection. Conditions e (first visit) and d (arrival at 21:59) were false.
- H19: a=true (08:30 meeting) selected Songting Hotel. Conditions b (flight arrival) and c (two nights) were false.

Failure Memory: 
- Always verify intercity leg type first (train = condition b true; all others = false) before evaluating other conditions.
- Validate meeting times strictly against 09:00 cutoff (e.g., 08:59 = true, 09:00 = false) and arrival times against 22:00 cutoff (arrival before 22:00 = condition d false).
- Enforce condition evaluation order (a → b → c) to prevent out-of-sequence logic errors.

## References
Consult a linked note when its description applies to the trip.

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Check if a meeting starts before 09:00 (a). 2. Verify intercity transport type (b): prioritize trains (b=true) over other modes. 3. Confirm 3+ consecutive nights (c). 4. Validate arrival time meets 22:00 threshold (d). 5. Check if lead guest's first visit (e). 6. Confirm group size ≥2 (f). 7. Apply first true condition; use default if all false.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation Order
Evaluate conditions strictly in this sequence: first check (a) meeting before 09:00, then (b) train arrival, then (c) three consecutive nights. Only use the default (d/e/f) if all three are false. Condition d (arrival time) is part of default logic.

### Time Validation
- **Condition a**: Verify meeting time is strictly before 09:00 (e.g., 08:59 is true; 09:00/09:10 false) using 24-hour format.
- **Condition d**: Compare arrival time to 22:00 cutoff. Arrivals at 22:00 or later (e.g., 22:30, 00:20 next day) trigger this condition. Convert local times to 24-hour format before comparison.

### Condition Mapping
- **a** → Qinglan Hotel (meeting before 09:00)
- **b** → Hechuan Hotel (train arrival after 22:00)
- **c** → Yunbo Hotel (three consecutive nights)
- Default → Songting Hotel

## References
Consult a linked note when its description applies to the trip.

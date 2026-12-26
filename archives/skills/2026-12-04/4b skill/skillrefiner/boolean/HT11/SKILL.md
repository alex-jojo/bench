name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.


### Condition Logic
Evaluate conditions in strict order: a → b → c → d → e → f. If any condition is true, select the corresponding hotel. If none are true, use the default.

### Condition Mappings
- **a (meeting before 09:00)** → Hechuan Hotel
- **b (train arrival)** → Yunbo Hotel
- **c (three consecutive nights)** → Qinglan Hotel
- **Default** → Yunbo Hotel
name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

## Condition Evaluation Rules
Evaluate conditions in order: a (meeting before 09:00) → b (train arrival) → e (first visit). The first true condition determines the hotel:
- a = Songting Hotel
- b = Yunbo Hotel
- e = Qinglan Hotel
- Default = Hechuan Hotel

## Key Constraints
- Avoid implicit condition-to-hotel mappings; verify against the problem's rules
- Prioritize evaluation order strictly
- Use the default only if all conditions are false
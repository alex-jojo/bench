---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

## Rules
- If (a OR c) is true, select Hechuan Hotel. This overrides other conditions unless explicitly excluded by a conflicting fact.
- If (b AND f) is true, select Yunbo Hotel. This takes precedence over other conditions when both b and f are true.
- If condition b is true (train arrival) and no other overriding condition is met, select Yunbo Hotel.
- If all conditions a, b, c are false, default to Qinglan Hotel. This includes cases where d, e, or f are true but not part of the ordered conditions.
- If condition a is true but other conditions (like d or e) contradict it, exclude Hechuan Hotel and follow the default or other rules.


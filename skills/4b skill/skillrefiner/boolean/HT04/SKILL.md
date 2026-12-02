name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Rules
1. If condition a (meeting starts before 09:00 on the day after check-in) is true, select 'Hechuan Hotel'.
2. If condition b (lead guest arrives by train) is true, select hotel based on train-specific criteria (arrival time and stay length are secondary but do not override b).
3. If condition c (at least three consecutive nights) or d (arrival at or after 22:00 on check-in date) is true, select 'Qinglan Hotel' as the default.
4. If all conditions are false, select 'Qinglan Hotel' as the most budget-friendly option.
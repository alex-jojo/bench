name: hotel-booking

description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Decision Rules
1. If condition b (train intercity leg) is true, select 'Hechuan Hotel'.
2. Else if condition c (three consecutive nights) is true, select 'Hechuan Hotel'.
3. Else if condition a (meeting before 09:00) is true, select 'Qinglan Hotel'.
4. Else if condition d (arrival at or after 22:00) is true and condition e (first visit) is false and condition f (multiple people) is true, select 'Qinglan Hotel'.
5. Else select 'Qinglan Hotel'.
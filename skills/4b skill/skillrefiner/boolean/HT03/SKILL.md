name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Conditions
1. If condition a is true, select hotel based on lead guest's meeting time (strictly before 09:00 on check-in day +1)
2. If condition b (train arrival) is true, select Yunbo Hotel if e (first visit) is true OR hotel is near train station
3. If condition c (3+ nights) is true, select Hechuan Hotel
4. If condition d (arrival >=22:00) is true, select Qinglan Hotel
5. If condition e (first visit) is true, select Songting Hotel
6. If condition f (group >=2) is true, select Yunbo Hotel

### Default
If none of the above, select Yunbo Hotel if e and f are true; otherwise select Songting Hotel
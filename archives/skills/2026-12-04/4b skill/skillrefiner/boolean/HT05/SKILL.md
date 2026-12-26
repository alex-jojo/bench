name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.


### Decision Logic
1. Check condition a (meeting before 09:00): if true, select Songting Hotel.
2. Check condition b (train arrival): if true, select Yunbo Hotel.
3. Check condition c (three-night booking): if true, select Hechuan Hotel.
4. If none of the above, check condition d (arrival after 22:00): if true, select Qinglan Hotel.
5. If none of the above, check condition e (first visit): if true, select Hechuan Hotel.
6. Default: select Hechuan Hotel.
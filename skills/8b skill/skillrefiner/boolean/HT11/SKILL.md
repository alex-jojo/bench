name: hotel-booking
description: Choose a hotel for a company business trip.

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

### Priority Rules
1. Evaluate conditions in strict order: a → b → c
2. If condition a (meeting before 09:00) is true, select Yunbo Hotel
3. If condition b (train arrival) is true, select Yunbo Hotel
4. If condition c (three consecutive nights) is true, select Hechuan Hotel
5. If all a/b/c are false, use default condition d (arrival timing) to select Qinglan Hotel
6. If condition e (first visit) is true and no other conditions apply, select Songting Hotel
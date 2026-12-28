---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## Rules
- If condition a (meeting before 09:00 on day after check-in) is true, select Qinglan Hotel.
- If condition b (train arrival) is true and a is false, select Yunbo Hotel.
- If condition c (three consecutive nights) is true and a and b are false, select Qinglan Hotel.
- If condition d (arrival after 22:00) is true and a, b, c are false, exclude Hechuan Hotel.
- If all conditions are false, select Songting Hotel.

## References
Consult a linked note when its description applies to the trip.

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---
## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Rules
- If condition b (train arrival) is true and e (first visit) is true:
  - If d (arrival after 22:00) is true, choose Yunbo Hotel.
  - If d is false, choose Hechuan Hotel.
- If condition a (meeting before 09:00) is true and d is true, choose Yunbo Hotel.
- If condition c (three nights) is true and a is false, choose Hechuan Hotel.
- If condition a and e are both true, choose Songting Hotel.
- Default: Hechuan Hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

## References
Consult a linked note when its description applies to the trip.

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

Evaluate the six facts (a-f) in order:
1. Check if a is true (meeting starts before 09:00 on day after check-in)
2. Check if b is true (train arrival, not coach/flight/car)
3. Check if c is true (3+ nights)
4. Check if d is true (arrival at or after 22:00 on check-in date)
5. Check if e is true (first visit)
6. Check if f is true (at least 2 people)
Use the first true condition; if none, default to 'Qinglan Hotel'.

## Company Evidence
Use the observations recorded for this company to guide the choice.

a = Meeting starts before 09:00 on day after check-in. 08:59 is true, 09:00 and 09:10 are false.
b = Final intercity leg is a train (not coach/flight/car)
c = Booking covers 3+ consecutive nights
d = Arrival at or after 22:00 on check-in date
e = Lead guest's first visit
f = At least 2 people on trip

## References
Consult a linked note when its description applies to the trip.

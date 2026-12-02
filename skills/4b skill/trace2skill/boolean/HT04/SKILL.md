---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Check condition a: Meeting starts before 09:00 on day after check-in (08:59 is valid).
2. If false, check condition b: Final intercity leg is a train (not coach/flight/car).
3. If false, check condition c: Booking covers at least three nights.
4. If false, check condition d: Arrival at or after 22:00 on check-in date.
5. If false, check condition e: First visit to destination.
6. If false, check condition f: At least two people on trip.
7. If none apply, select default hotel: "Qinglan Hotel".

## Company Evidence
Use the observations recorded for this company to guide the choice.

a = Meeting starts strictly before 09:00 on the morning after check-in (08:59 is true)
b = Final intercity leg is a train (not coach, flight, or car)
c = Booking covers at least three consecutive nights
d = Arrival at or after 22:00 on check-in date
e = Lead guest's first visit to destination
f = At least two people on trip

Evaluate conditions a-f in order: 1. Check a (meeting before 09:00). 2. If false, check b (train arrival). 3. If false, check c (3+ nights). 4. If false, check d (arrival after 22:00). 5. If false, check e (first visit). 6. If false, use default. Apply first true condition's hotel rule.

## References
Consult a linked note when its description applies to the trip.

Condition Mapping Guide - Explain how each condition (a-d) maps to hotel options
Condition Evaluation Guide - Detailed steps on transport method, arrival time, and condition priority

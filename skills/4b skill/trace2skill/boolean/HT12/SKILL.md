# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

Evaluate conditions in order: a (meeting before 09:00), b (train arrival), c (three nights), d (22:00 cutoff), e (first visit), f (multiple people). Use the first true condition. If none apply, default to 'Qinglan Hotel'. Confirm all six facts (a, b, c, d, e, f) are correctly applied. Apply condition-specific checks: b is true only for train arrival (not bus, flight, or car).

## Company Evidence
Use the observations recorded for this company to guide the choice.

Evaluate conditions in order: 

**a**. Meeting starts before 09:00 on day after check-in (08:59 is true). 
**b**. Final intercity leg is by train (not coach, flight, or car). 
**c**. Booking covers 3+ consecutive nights. 
**d**. Arrival at or after 22:00 on check-in date. 
**e**. Lead guest's first visit. 
**f**. At least 2 people on trip. Use first true condition; default is 'Qinglan Hotel' if all false.

## References
Consult a linked note when its description applies to the trip.

- [condition-explanation](references/condition-explanation.md)


## File references/condition-explanation.md

## Condition Explanation

**a**: Meeting starts before 09:00 on day after check-in.
**b**: Final intercity leg is a train (not coach, flight, or car).
**c**: Booking covers at least three consecutive nights.
**d**: Arrival at or after 22:00 on check-in date.
**e**: Lead guest's first visit.
**f**: At least two people on trip.

Evaluate in order: a → b → c → d (if all false, use default).


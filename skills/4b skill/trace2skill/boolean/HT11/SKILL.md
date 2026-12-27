# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

Evaluate the three conditions in order:
1. Check if condition a (meeting starts before 09:00) is true.
2. If false, check condition b (train arrival and ignore local transfers).
3. If false, check condition c (three consecutive nights). Use the first true condition. If all false, apply the default (Songting Hotel).

## Company Evidence
Use the observations recorded for this company to guide the choice.

List the six facts: a, b, c, d, e, f. Each fact must be evaluated exactly once across the three conditions. Use these to assess the conditions in order: a → b → c. If all false, use the default. Facts:
- a: Meeting starts before 09:00 on the morning after check-in (08:59 is true)
- b: Final intercity leg is a train (not bus, flight, or car)
- c: Booking covers at least three consecutive nights
- d: Arrival at or after 22:00 on check-in date
- e: Lead guest's first visit to destination
- f: At least two people on the trip

## References
Consult a linked note when its description applies to the trip.

[condition-explanation.md](references/condition-explanation.md) - Detailed breakdown of each condition and its application
[-] arrival-time-check.md: Guidance on evaluating condition d (22:00 cutoff)


## File references/condition-explanation.md

## Condition Explanation

**a**: Meeting starts strictly before 09:00 on the morning after check-in. 08:59 is true, 09:00 and 09:10 are false.

**b**: Use the lead guest's final intercity leg (train only). Ignore local transfers.

**c**: Booking covers at least three consecutive nights.

**d**: Arrival at or after 22:00 on check-in date.

**e**: Lead guest's first visit to destination.

**f**: At least two people on the trip.

Evaluate conditions in order. Use first true condition; default if all false.


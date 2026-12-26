# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c. Stop at first true condition.
2. For condition b: if final intercity leg is train (not bus, flight, or car), select Yunbo Hotel.
3. For condition d: if arrival is at or after 22:00 on check-in date, use Songting Hotel.
4. For condition c: if booking covers at least three nights, use Hechuan Hotel.
5. Default to Qinglan Hotel if none apply.

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. Evaluate conditions in order: a (meeting before 09:00 on day after check-in), b (train arrival), c (three nights). Apply first true condition.
2. Check arrival time against 22:00 cutoff (condition d) and lead guest's first visit (condition e).
3. Verify at least two people on the trip (condition f). List all six facts (a, b, c, d, e, f) exactly once across conditions.

## References
Consult a linked note when its description applies to the trip.

[Condition B Explanation](references/condition-b.md)
[Condition D Explanation](references/condition-d.md)


## File references/condition-b.md

Condition b applies only to train travel (not flights, buses, or cars). Use this rule when the lead guest arrives by train.

## File references/condition-d.md

Condition d requires arrival at or after 22:00 on check-in date. Arrivals before this time do not satisfy this condition.


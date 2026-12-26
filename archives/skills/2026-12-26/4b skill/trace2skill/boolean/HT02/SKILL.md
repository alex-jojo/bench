# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Evaluate conditions a-f in strict order. Apply the first true condition. If all false, select default 'Qinglan Hotel'.

a = Meeting before 09:00 on check-in day (08:59 true, 09:00/09:10 false)
b = Final intercity leg is a train (not bus, flight, or car) → Yunbo Hotel
nc = Booking covers at least 3 consecutive nights → Hechuan Hotel
d = Arrival at or after 22:00 on check-in date → Qinglan Hotel
e = Lead guest's first visit to destination
f = At least 2 travelers including lead guest

Each of the six facts (a-f) must be used exactly once across conditions.

## References
Consult a linked note when its description applies to the trip.

[Condition Logic](references/condition-explanation.md) for detailed rules and prioritization


## File references/condition-explanation.md

## Condition Logic
- Always check conditions in order (a, b, c, d, e, f)
- Use default only when all conditions are false
- When multiple conditions are true, default is the safest choice
- Fact a: Meeting time must be before 09:00
- Fact b: Train travel determines condition b
- Fact c: Minimum 3 nights required
- Fact d: Arrival time cutoff at 22:00
- Fact e: First-time visitor flag
- Fact f: Minimum 2 people on trip


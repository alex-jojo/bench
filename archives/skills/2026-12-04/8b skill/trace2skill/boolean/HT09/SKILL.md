# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a (meeting before 09:00) → b (train arrival) → c (3+ consecutive nights). 2. Map first true condition to its hotel: a→Songting, b→Qinglan, c→Hechuan. 3. Use default (Yunbo Hotel) only if all conditions are false. 4. Validate arrival time ≥22:00 (d) and first-time visitor status (e) as secondary checks if needed.

## Company Evidence
Use the observations recorded for this company to guide the choice.

Facts:
- a: Meeting starts strictly before 09:00 AM on check-in day's morning (08:59 = true)
- b: Train arrival (true) vs intercity coach/flight/car (false)
- c: Booking covers ≥3 consecutive nights
- d: Arrival ≥22:00 on check-in date (true) vs earlier (false)
- e: Lead guest's first visit (true)
- f: At least two people on trip (true)

Evaluation order: a → b → c. Always prioritize explicitly stated trip attributes over inferred data.

## References
Consult a linked note when its description applies to the trip.

- [condition-mapping](references/condition-mapping.md)


## File references/condition-mapping.md

## Condition-to-Hotel Mapping
- **a (meeting before 09:00)** → Songting Hotel
- **b (train arrival)** → Qinglan Hotel
- **c (3+ consecutive nights)** → Hechuan Hotel
- **Default (all conditions false)** → Yunbo Hotel


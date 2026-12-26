# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → d. Apply first true condition; use default if all false.
2. Conditions use logical syntax: X AND (Y OR Z), or X OR (Y AND Z).
3. Map valid conditions to hotels: b → Songting Hotel, d → Qinglan Hotel, f → Hechuan Hotel

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. Check meeting time against 09:00 cutoff (condition a)
2. Verify intercity leg type (train = condition b true, bus/flight/car = false)
3. Confirm booking spans ≥3 nights (condition c)
4. Validate arrival ≥22:00 on check-in date (condition d)
5. Confirm first visit (condition e)
6. Ensure ≥2 people on trip (condition f)

- For condition b: train travel triggers this condition (not coach, flight, or car)
- For condition d: arrival must be at or after 22:00 local time

## References
Consult a linked note when its description applies to the trip.


## References

Consult [Condition-Evaluation-Guide.md](references/condition-evaluation-guide.md) for cutoff times and train-specific logic.
See [Condition-Mapping.md](references/condition-mapping.md) for hotel assignments based on valid conditions.

## File references/condition-evaluation-guide.md

---
name: condition-evaluation-guide
description: Guide for evaluating hotel booking conditions in order

## Condition Priority
1. Always check condition a (meeting time) first
2. Then condition b (intercity leg type)
3. Next condition c (stay duration)
4. Finally condition d (arrival time)

## Critical Checks
- For condition d: arrival must be at or after 22:00 local time
- For condition b: train travel (not bus, flight, or car) triggers this condition
- For condition c: verify three consecutive nights in booking

## File references/condition-mapping.md

---
name: condition-mapping
description: Hotel assignments based on valid conditions

### Condition Mapping
- Condition b (train travel) → Songting Hotel
- Condition d (arrival ≥22:00) → Qinglan Hotel
- Condition f (≥2 people) → Hechuan Hotel


# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: a → b → c → default. Stop at the first true condition.
2. For condition a: Verify meeting starts strictly before 09:00 (e.g., 08:59 is true, 09:00 is false).
3. For condition b: Confirm lead guest's final intercity transport is a train (high-speed or conventional). Reject flights, buses, or cars.
4. For condition c: Ensure booking covers ≥3 consecutive nights.
5. If all conditions a, b, c are false, select the default hotel (Qinglan Hotel).
6. For time-based conditions: Use local destination clocks (e.g., 22:00 is the cutoff for condition d).
7. Map the first true condition to its corresponding hotel using the Condition-to-Hotel Mapping table.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- **Condition a**: Meeting starts strictly before 09:00 (e.g., 08:30 valid, 09:00 invalid). Example: H19's 08:30 meeting triggered condition a.
- **Condition b**: Only trains (high-speed or conventional) qualify as final intercity transport. Example: H18's train arrival triggered condition b.
- **Condition c**: Minimum 3 consecutive nights required. Example: H20's 3-night stay triggered condition c.
- **Condition d**: Arrival at or after 22:00 on check-in date (e.g., 22:00 valid, 21:59 invalid).
- **Condition e**: First-time visit status affects hotel selection (e.g., H13's first visit combined with train arrival triggered Qinglan Hotel).
- **Condition f**: At least two people required (including lead guest). Example: H18's 2-person trip satisfied condition f.
- **Default rule**: If a, b, c are all false, select Qinglan Hotel. Example: H14's early arrival (d=false), first visit (e=true), and 1-night stay (c=false) triggered default.

## References
Consult a linked note when its description applies to the trip.

[Condition-to-Hotel Mapping](references/condition-mapping.md): Detailed mappings between conditions and hotel options.
[Condition Evaluation Guide](references/condition-evaluation.md): How to systematically assess a-f for hotel selection.


## File references/condition-evaluation.md

# Condition Evaluation Guide

### Evaluation Order
Conditions are assessed in sequence: a → b → c → default. The first true condition determines the hotel.

### Fact Mapping
Each of the six facts (a-f) is used exactly once across the three conditions. For example:
- Condition a: Meeting starts before 09:00 on the morning after check-in.
- Condition b: Final intercity transport is a train (high-speed or conventional), not bus/flight/car.
- Condition c: Booking covers ≥3 consecutive nights.
- Condition d: Arrival at or after 22:00 on check-in date.
- Condition e: First visit to destination city.
- Condition f: ≥2 people on trip (including lead guest).

### Default Case
If all conditions are false, select Qinglan Hotel.

## File references/condition-mapping.md

# Condition-to-Hotel Mapping

- **Condition a**: Songting Hotel
- **Condition b**: Yunbo Hotel
- **Condition c**: Hechuan Hotel
- **Default**: Qinglan Hotel


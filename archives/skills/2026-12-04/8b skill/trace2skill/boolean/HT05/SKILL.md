# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. **Evaluate conditions strictly in order**: a → b → c. Use the first true condition's mapped hotel. 2. **Default logic**: If a/b/c are false, apply d/e/f (arrival ≥22:00, first visit, ≥2 people). 3. **Hotel mapping**: a=Qinglan, b=Hechuan, c=Yunbo, default=Songting. 4. Verify all times are local to the destination.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Conditions
a = Meeting starts strictly before 09:00 on check-in day (08:59 is true)
b = Train arrival (not coach/flight/car)
c = Booking covers ≥3 consecutive nights
d = Arrival ≥22:00 on check-in date
 e = Lead guest's first visit
f = ≥2 people on trip

### Evaluation Order
Check conditions a → b → c first. If none apply, use the default. Train arrivals (b=true) and early meetings (a=true) must be prioritized. Time thresholds: 09:00 (a=false), 22:00 (d=true). Verify intercity leg type for condition b.

### Failure Patterns
- Condition order overrides: Fact a (meeting before 09:00) took precedence in H06 but was overridden by other conditions.
- Default logic: d/e/f only affect default choice when a/b/c are false. Do not use d/e/f to override primary conditions.

## References
Consult a linked note when its description applies to the trip.

[Arrival Time Rules](references/arrival-time-rules.md) | [Condition Mapping Guide](references/condition-mapping.md) | [Time Calculation Guide](references/time-calculation.md) | [Condition Evaluation](references/condition-evaluation.md)


## File references/arrival-time-rules.md

## Arrival Time Evaluation Rules
- **Condition d** is true if arrival occurs at 22:00 or later (local time) on check-in date.
- 23:00 → true, 21:59 → false, 22:00 → true, 00:20 next day → true.
- Always use local destination time, not time zone-adjusted values.

## File references/condition-evaluation.md

## Condition Evaluation Workflow
1. **Condition a**: Check if a meeting starts strictly before 09:00 on the day after check-in.
2. **Condition b**: Confirm lead guest's final intercity leg is a train (high-speed or conventional). Ignore local transfers.
3. **Condition c**: Verify at least three consecutive nights booked.

Use the first true condition to select the hotel. If all fail, use the default option.

## File references/condition-mapping.md

## Condition to Hotel Mapping

| Condition | Hotel       |
|-----------|-------------|
| a         | Qinglan     |
| b         | Hechuan     |
| c         | Yunbo       |
| Default   | Songting    |

Always verify the lead guest's intercity leg type for condition b.

## File references/time-calculation.md

### Time Calculation Guide
1. Check-in date is the first night's arrival date.
2. The day after check-in is the next calendar date.
3. 22:00 is the cutoff for condition d (arrival time).
4. 09:00 is the cutoff for condition a (meeting time).
5. Always map times to their respective calendar dates before evaluating conditions.


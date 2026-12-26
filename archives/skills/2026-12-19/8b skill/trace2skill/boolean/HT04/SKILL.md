# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions **a → b → c** in strict sequence. Use first true condition's mapped hotel. 2. For condition a, confirm meeting starts strictly before 09:00 (e.g., 08:59 is true, 09:00 is false). 3. For condition b, verify lead guest's final intercity leg is a train (high-speed or conventional). 4. For condition c, ensure booking covers ≥3 consecutive nights. 5. Cross-verify with [Condition Mapping](references/condition-mapping.md). 6. If all conditions false, use Songting Hotel as default.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Critical Checks
- **Condition a**: Validate meeting time < 09:00 (e.g., 08:20 = true, 09:00 = false).
- **Condition b**: Confirm intercity leg is train (true) or coach/flight/car (false).
- **Condition c**: Ensure ≥3 consecutive nights booked.
- **Condition d**: Compare arrival time to 22:00 cutoff (arrival ≥22:00 = true).
- **Condition e/f**: First visit (e) and group size (f) are evaluated **after** a → b → c sequence.

### Success Patterns
- Prioritize condition checks in order.
- Use explicit time comparisons for a/d.
- Map conditions to hotels explicitly: a=Qinglan, b=Yunbo, c=Hechuan, default=Songting.
- Include condition e for single travelers to simplify selection.

## References
Consult a linked note when its description applies to the trip.


## References

[Condition Mapping](references/condition-mapping.md) - Details how each condition (a-f) maps to the four hotel options.

## File references/condition-mapping.md

## Condition-to-Hotel Mapping

- **Condition a (meeting before 09:00)** → Qinglan Hotel
- **Condition b (train arrival)** → Yunbo Hotel
- **Condition c (3+ nights)** → Hechuan Hotel
- **Default** → Songting Hotel

Always use the first true condition's mapped option.


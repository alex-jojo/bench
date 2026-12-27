# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

## Company Evidence
Use the observations recorded for this company to guide the choice.

1. Evaluate conditions in order: a → b → c. Use the first true condition. Default applies if all are false.
2. For condition a: Meeting starts before 09:00 on the morning after check-in (08:59 is true, 09:00 and 09:10 are false).
3. For condition b: Final intercity leg must be a train (not bus, flight, or car). Apply Yunbo Hotel if true.
4. For condition c: Booking covers at least three consecutive nights. Apply Hechuan Hotel if true.
5. For condition d: Hotel arrival must be at or after 22:00 on check-in date (or next day 00:20). Arrival before 22:00 makes d false.
6. Check if lead guest's first visit (condition e) applies.
7. Ensure at least two people are on the trip (condition f).

## References
Consult a linked note when its description applies to the trip.

[Condition Mapping](references/condition-mapping.md)
[Condition Evaluation](references/condition-evaluation.md)


## File references/condition-evaluation.md

### Condition Evaluation Guide
- Always evaluate conditions a, b, c in sequence. If a condition is true, select its hotel and ignore later conditions.
- For condition d: Arrival must be at or after 22:00 on the check-in date.
- All six facts (a, b, c, d, e, f) must be reviewed to ensure correct hotel selection.

## File references/condition-mapping.md

## Condition to Hotel Mapping
- **Condition a**: Songting Hotel (meeting before 09:00)
- **Condition b**: Yunbo Hotel (train arrival)
- **Condition c**: Hechuan Hotel (3+ nights)
- **Default**: Qinglan Hotel


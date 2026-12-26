# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict order: (e AND f) first, then d, then b. Stop at the first true condition.
2. For condition d, strictly compare arrival time to 22:00 on check-in date (e.g., 21:59 = false, 22:00+ = true).
3. For condition b, confirm lead guest's final leg is a train (true for trains, false for bus/car/flight).
4. Verify three-night stays (condition c) by checking check-in/check-out dates.
5. Confirm first-visit status (condition e) from trip metadata.
6. Map true conditions to hotels using the predefined condition-to-hotel mapping.
7. If all conditions are false, select the default hotel.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Always evaluate conditions in the exact sequence: (e AND f) → d → b.
- For time-sensitive conditions: 08:59 is strictly before 09:00 (a), 22:00+ is true for d.
- Use the following condition-to-hotel mapping:
  - (e AND f) = Hechuan Hotel
  - d = Yunbo Hotel
  - b = Qinglan Hotel
  - Default = Songting Hotel
- Example: If arrival is at 20:30 on check-in date (d = false), but e AND f are true, select Hechuan Hotel.
- Example: If lead guest arrives via train (b = true), select Qinglan Hotel even if d is false.

## References
Consult a linked note when its description applies to the trip.

[Condition-Hotel Mapping](references/condition-mapping.md): Clear table linking conditions to hotel choices
[Condition Evaluation Examples](references/condition-evaluation.md): Time threshold checks and condition logic


## File references/condition-evaluation.md

```markdown
# Condition Evaluation Examples

## Time Thresholds
- **Condition a (Meeting before 09:00)**: 08:59 = true, 09:00 = false
- **Condition d (Arrival ≥22:00)**: 22:00 = true, 21:59 = false

## Condition Logic
- **e AND f**: First visit AND ≥2 travelers → Hechuan Hotel (e.g., H11)
- **d**: Late arrival → Yunbo Hotel (e.g., H12)
- **b**: Train arrival → Qinglan Hotel (e.g., H04)

## Success Cases
- H04: b = true → Qinglan Hotel
- H11: e AND f = true → Hechuan Hotel
- H12: d = true → Yunbo Hotel
```

## File references/condition-mapping.md

```markdown
# Condition-Hotel Mapping

| Condition | Hotel Selection |
|----------|------------------|
| e AND f | Hechuan Hotel |
| d       | Yunbo Hotel |
| b       | Qinglan Hotel |
| Default | Songting Hotel |

*Evaluate conditions in order and select the first matching hotel.*

## Evaluation Order
1. Check if e (first visit) AND f (≥2 travelers) are true → Hechuan Hotel
2. If false, check d (arrival ≥22:00) → Yunbo Hotel
3. If false, check b (train arrival) → Qinglan Hotel
4. Default to Songting Hotel if all false
```


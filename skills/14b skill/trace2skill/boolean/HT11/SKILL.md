# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Evaluate conditions in sequence: check if any three-fact combination matches a hotel's required criteria, using the first true match. Submit the corresponding hotel name from the options.

1. Evaluate conditions in strict order: a (early meeting) → b (train arrival) → c (three-night stay) → default. Use the first true condition to select the hotel.
2. For time-based conditions (a and d):
   - a: Meeting starts strictly before 09:00 on the morning after check-in (e.g., 08:59 = true, 09:00 = false).
   - d: Arrival at/after 22:00 on check-in date (e.g., 22:00 = true, 21:59 = false).
3. Verify intercity leg type for condition b: trains (including high-speed) = true; buses, flights, or cars = false.
4. Confirm trip duration (≥3 nights) for condition c.
5. Map true conditions to hotels: a→Songting, b→Yunbo, c→Hechuan, default→Qinglan.
6. Apply default only if all three conditions are false.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Validate time thresholds with literal precision (e.g., 08:59 is true, 09:00 is false).
- Explicitly confirm intercity leg type for condition b (trains only = true).
- Verify trip duration explicitly for condition c (≥3 nights).
- Document first visit status (e) from trip description.
- Check group size (f) from trip details (e.g., "traveling alone" = false).
- Apply default selection only when conditions a, b, and c are all false.
Examples:
- When a (early meeting) and e (first visit) are true, select Hechuan Hotel (H04).
- When b (train arrival) and c (three-night stay) are true, select Hechuan Hotel (H06).
- When d (arrival ≥22:00) is true and e (first visit) is false, select Yunbo Hotel (H07).
- When e (first visit), d (late arrival), and c (three-night stay) are true, select Hechuan Hotel (H01).
- When b (train arrival) is true, prioritize it over other conditions (e.g., d or e) (H09).
- When (c AND e) is true (3-night stay + first visit), select Hechuan Hotel (H10).
- When a (early meeting) AND c (3-night stay) are true, select Hechuan Hotel (H15).
- When e (first visit) AND b (train arrival) AND d (late arrival) are true, select Yunbo Hotel (H14).

## References
Consult a linked note when its description applies to the trip.

[Condition-Hotel Mapping Table](references/condition-mapping.md) - Direct associations between true conditions and hotel selections.
[Fact-to-Condition Mapping Guide](references/classification-evidence.md) - Systematic evaluation of trip facts against conditions.


## File references/classification-evidence.md

---
name: classification-evidence
description: Mapping of trip facts to evaluation conditions
---
## Fact-to-Condition Mapping

**Condition d (arrival cutoff):**
- False: Arrival before 22:00 (19:30, 20:40, 21:59)
- True: Arrival at/or after 22:00 (22:00, 00:20 next day)

**Condition b (transport type):**
- False: Coach, flight, or car
- True: Train (high-speed or conventional)

**Condition c (nights):**
- Booking duration ≥3 consecutive nights

**Condition a (meeting time):**
- Meeting starts <09:00 on day after check-in

**Condition e (first visit):**
- Lead guest's first visit to destination

**Condition f (group size):**
- ≥2 people including lead guest

## File references/condition-mapping.md

```markdown
# Condition-Hotel Mapping

## Direct Associations
| True Condition | Hotel Selection |
|----------------|-----------------|
| a (early meeting) | Songting Hotel |
| b (train arrival) | Yunbo Hotel |
| c (3+ nights) | Hechuan Hotel |
| Default | Qinglan Hotel |

## Notes
- Evaluate conditions in order: a → b → c → default.
- Use the first true condition in the sequence.
- Default applies only when all conditions are false.
- Temporal conditions:
  - a: Meeting before 09:00 on check-in's next morning
  - d: Arrival at/after 22:00 on check-in date
- Inter-city leg type determines b (trains only = true)
```


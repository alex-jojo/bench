# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions in strict sequence: a → b → c → default. Select the first true condition.
2. For time comparisons:
   - a: Meeting starts strictly before 09:00 (e.g., 08:59 is true, 09:00 is false)
   - d: Arrivals at or after 22:00 on check-in date (e.g., 22:00 is true, 21:59 is false)
3. Validate transport mode for condition b: only trains (including high-speed/conventional) count as true.
4. Confirm minimum 3 consecutive nights for condition c: 2-night stays disqualify this condition.
5. Verify all six facts (a-f) against trip details before condition evaluation.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Example: In H03, incorrect evaluation of a (meeting at 08:30 should trigger a) and d (arrival at 20:30 must be false) caused failure. Always validate time comparisons against explicit cutoffs.
- Success Memory: In H13, meeting before 09:00 (condition a) mapped directly to Songting Hotel.
- Default Selection: Valid when all conditions (a-c) are false (e.g., H01).

## References
Consult a linked note when its description applies to the trip.

[Temporal Condition Examples](references/temporal-conditions.md): Detailed examples of evaluating a and d with time comparisons
[Condition-to-Hotel Mapping](references/condition-mapping.md): Explicitly associates evaluated conditions with their corresponding hotel selections


## File references/condition-mapping.md

---
name: condition-mapping
description: Maps evaluated conditions to hotel options.
---

## Condition-to-Hotel Mapping

Each true condition or the default maps to one hotel:

- **Condition a (meeting before 09:00):** Songting Hotel  
- **Condition b (train as final leg):** Yunbo Hotel  
- **Condition c (≥3 consecutive nights):** Hechuan Hotel  
- **Default (all conditions false):** Qinglan Hotel  

*Note: This mapping aligns with the task's ordered evaluation and hotel selection logic.*


## File references/temporal-conditions.md

---
name: temporal-conditions
description: Examples of evaluating time-based conditions
---

## Condition a Evaluation
**Meeting starts strictly before 09:00**  
✅ True: 08:45, 08:59  
❌ False: 09:00, 09:10  

## Condition d Evaluation
**Arrival compared to 22:00 check-in cutoff**  
✅ True: 22:00, 00:20 (next day)  
❌ False: 19:30, 20:40, 21:59  

## Example Workflow
1. Parse check-in date and arrival time from trip details  
2. Compare arrival time to 22:00 using local time zone  
3. Apply condition d's truth table to determine status


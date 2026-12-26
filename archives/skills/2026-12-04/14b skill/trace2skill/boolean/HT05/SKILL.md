# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict order: a → b → c → d → e → f.
2. Select the first true condition’s corresponding hotel; ignore subsequent conditions.
3. If all conditions are false, use the default hotel (Qinglan Hotel).
4. Hotel mappings:
   - a (meeting < 09:00) → Songting Hotel
   - b (train arrival) → Yunbo Hotel
   - c (≥3 nights) → Hechuan Hotel
   - d (arrival ≥ 22:00) → Qinglan Hotel
   - Default → Qinglan Hotel
5. Verify condition evaluations using references/condition-priority.md and references/fact-check.md.

## Company Evidence
Use the observations recorded for this company to guide the choice.

- Always verify all six facts (a-f) explicitly against trip details.
- Map conditions to hotels using the task’s priority order: a > b > c > d > e > f > default.
- Example: If a is true (meeting before 09:00), select Songting Hotel immediately.
- For time-based conditions (a and d), explicitly compare against thresholds:
   - a: meeting starts before 09:00 (e.g., 08:30 is true)
   - d: arrival at or after 22:00 on check-in date (e.g., 22:00 = true, 20:30 = false)
- Success Cases:
   - H04: d = true → Qinglan Hotel
   - H13: b = true + c = true → Qinglan Hotel
   - H16: d = true → Qinglan Hotel
   - H19: Default → Qinglan Hotel

## References
Consult a linked note when its description applies to the trip.

- [Condition Evaluation Order](references/condition-priority.md): Detailed examples of ordered condition checks.
- [Fact Verification Checklist](references/fact-check.md): Step-by-step guide to identifying all six facts.
- [Transport Mode Classification](references/transport-modes.md): Maps intercity transport types to condition b status.
- [Condition-to-Hotel Mapping](references/condition-mapping.md): Explicit hotel assignments per condition.


## File references/condition-mapping.md

---
name: condition-mapping
description: Explicit mapping between evaluation conditions and hotel selections
---

## Condition-to-Hotel Mapping

| Condition | Hotel Selection       |
|----------|-----------------------|
| a (true) | Songting Hotel        |
| b (true) | Yunbo Hotel           |
| c (true) | Hechuan Hotel         |
| d (true) | Qinglan Hotel         |
| Default  | Qinglan Hotel         |

**Validation Rules:**
- Evaluate conditions in order: a → b → c → d → e → f
- For condition d, arrival at or after 22:00 triggers Qinglan Hotel
- Condition a applies when meeting starts before 09:00 (e.g., 08:30)

## File references/condition-priority.md

---
name: condition-priority
description: Ordered condition evaluation examples
---
## Condition Evaluation Order Rules
1. **Strict Sequence**: Always evaluate conditions in the order a → b → c → d → e → f.
2. **First True Wins**: Stop evaluation immediately when the first true condition is found.
3. **Hotel Mapping**: 
   - a → Songting Hotel
   - b → Yunbo Hotel
   - c → Hechuan Hotel
   - d → Qinglan Hotel
   - Default → Qinglan Hotel
4. **Example**: 
   - If a meeting starts at 08:30 (a=true), select Songting Hotel regardless of other facts.

## File references/fact-check.md

```markdown
# Fact Verification Checklist

## Step 1: Check Condition a
- Meeting starts strictly before 09:00 (e.g., 08:59 is true, 09:00 is false)

## Step 2: Check Condition b
- Lead guest's final intercity leg is by train (true) or bus/flight/car (false)

## Step 3: Check Condition c
- Booking covers at least three consecutive nights

## Step 4: Check Condition d
- Arrival at or after 22:00 on check-in date (e.g., 22:00 = true, 20:30 = false)

## Step 5: Check Condition e
- Lead guest's first visit to the destination city

## Step 6: Check Condition f
- At least two people on the trip (including lead guest)
```

## File references/transport-modes.md

## Transport Mode Classification for Condition b
| Transport Type      | Condition b Status |
|---------------------|--------------------|
| High-speed train    | ✅ true            |
| Conventional train  | ✅ true            |
| Flight              | ❌ false           |
| Car                 | ❌ false           |
| Bus                 | ❌ false           |

Use this table to evaluate condition b: only trains (any type) trigger true status for intercity transport evaluation.


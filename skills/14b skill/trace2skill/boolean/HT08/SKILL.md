# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
1. Evaluate conditions in strict sequence: a → b → c. Stop at the first true condition.
2. For time-based conditions (a and d), compare against exact cutoffs (09:00 and 22:00) using 24-hour format.
3. For condition b, classify travel mode: trains (any type) = true; flights, buses, or cars = false.
4. Explicitly validate condition f: confirm at least two people are traveling (including lead guest). If false, exclude hotels dependent on this condition.
5. Map the first true condition to its corresponding hotel option (a→Songting, b→Yunbo, c→Hechuan, default→Qinglan).
6. If all conditions are false, use Qinglan Hotel as default.
7. Submit the exact hotel name from [Songting, Yunbo, Hechuan, Qinglan].

## Company Evidence
Use the observations recorded for this company to guide the choice.

- **Critical Failures**: Incorrect arrival time evaluation (e.g., 21:59 = false for d), first-true order violation (e.g., skipping conditions), and misapplied condition-to-hotel mappings.
- **Order Matters**: Evaluate conditions in sequence (a → b → c). Skipping or reordering leads to errors.
- **Time Cutoffs**: Arrivals before 22:00 on the check-in date invalidate condition d. Use explicit time comparisons (e.g., 22:00 = true, 21:59 = false).
- **Explicit Mapping**: Hotel selections must follow logical derivations from conditions (e.g., 3-night stay = c, first visit = e, arrival time = d).
- **Example 1 (H02):** When e (first visit) = true, b (train arrival) = true, and a (early meeting) = true → select Songting Hotel.
- **Example 2 (H06):** When c (three-night stay) = true → select Songting Hotel.
- **Example 3 (H08):** When c (three-night stay) = true → select Hechuan Hotel.
- **Example 4 (H09):** When a (08:59 meeting) AND f (2 travelers) = true → select Qinglan Hotel.
- **Example 5 (H10):** When c (three-night stay) = true → select Songting Hotel. Note: Condition c may map to different hotels based on instance-specific criteria.
- **Success Case H11**: Lead guest traveled via high-speed train (b = true), stayed three nights (c = true), and arrived at 22:30 (d = true). The first true condition (d) mapped to Hechuan Hotel, confirmed correct.
- **Success Case H13**: Same conditions as H11 (b, c, d) → Hechuan Hotel selected.
- **Observed Pattern**: When e (first visit) is true and a (meeting before 09:00) is true, select **Songting Hotel**.

## References
Consult a linked note when its description applies to the trip.

[Condition-to-Hotel Mapping](references/condition-mapping.md): Detailed examples of how each condition (a, b, c, d) corresponds to specific hotel choices.
[Condition Evaluation Guide](references/condition-evaluation.md): Detailed rules for validating arrival times, transport modes, and evaluation order.


## File references/condition-evaluation.md

```markdown
# Condition Evaluation Guide

## Time Threshold Validation
For condition d:
- Compare arrival datetime to 22:00 on check-in date
- Valid examples: 22:00 same day, 23:59 same day, 00:20 next day
- Invalid examples: 21:59 same day, 00:19 next day

## Transport Mode Mapping
For condition b:
- Trains (high-speed or conventional passenger) = true
- Cars, buses, flights = false

## Evaluation Order
Always check conditions in this sequence: a → b → c. The first true condition determines the selection, regardless of other conditions.

## Traveler Count Validation
For condition f:
- At least two people must be traveling (including lead guest). If false, exclude hotels dependent on this condition.
```

## File references/condition-mapping.md

---
name: condition-mapping
description: Maps evaluated conditions to hotel options.
---

## Condition-to-Hotel Mapping Examples

### Condition a (Meeting before 09:00)
- **True**: Select **Qinglan Hotel** (early check-in required)
- **False**: Proceed to next condition

### Condition b (Train arrival)
- **True**: Select **Yunbo Hotel** (train-specific support)
- **False**: Proceed to next condition

### Condition c (≥3 nights)
- **True**: Select **Songting Hotel** (multi-night stay)
- **False**: Proceed to next condition

### Condition d (Arrival ≥22:00)
- **True**: Select **Hechuan Hotel** (late-night arrival support)
- **False**: Use default (Qinglan Hotel)

### Default (No conditions met)
- Select **Qinglan Hotel** (standard option)


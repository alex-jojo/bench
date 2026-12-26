# Complete skill directory

## File SKILL.md

---
name: hotel-booking
description: Choose a hotel for a company business trip.
---

## Booking Procedure
Read the trip and submit one exact hotel name from the options.

1. Evaluate conditions strictly in order: a → b → c. Use first true condition's mapped hotel.
2. For condition a: 08:59 = true, 09:00+ = false. For condition d: arrival ≥22:00 = true, before = false.
3. If all primary conditions (a-c) fail, evaluate default logic: check d/e/f facts explicitly.
4. Confirm all six facts (a-f) are applied exactly once across conditions.

## Company Evidence
Use the observations recorded for this company to guide the choice.

### Condition Evaluation Workflow
Evaluate conditions in this exact order: a → b → c. Use the first true condition; if all false, apply the default. Each condition uses unique facts from the six provided.

### Success Patterns
- **Condition a (early meeting)**: Instance H04 (08:30 meeting) and H08 (08:59 meeting) both triggered Qinglan Hotel selection.
- **Condition c (three consecutive nights)**: Explicitly verify night counts before evaluating other conditions. This pattern reliably selects Qinglan Hotel.
- **Condition b (train arrival)**: Instance H20 (train arrival) selected Songting Hotel.
- **Condition d (arrival ≥22:00)**: Instance H12 (22:00 arrival) selected Yunbo Hotel.

### Default
If all conditions false, default to Qinglan Hotel.

## References
Consult a linked note when its description applies to the trip.

[Condition Mapping](references/condition-mapping.md) for detailed hotel-condition correlations
[Condition Details](references/condition-details.md) for standardized interpretation of all conditions


## File references/condition-details.md

# Condition Evaluation Guide
- **Condition a**: Meeting <09:00 AM next day
- **Condition b**: Train arrival (high-speed or conventional) only
- **Condition c**: ≥3 consecutive nights
- **Condition d**: Arrival ≥22:00 on check-in date
- **Condition e**: First visit to destination
- **Condition f**: ≥2 people on trip

## File references/condition-mapping.md

## Condition-Hotel Mapping
- **Condition a**: Meeting before 09:00 AM next day → Qinglan Hotel
- **Condition b**: Train arrival (conventional/high-speed) → Yunbo Hotel
- **Condition c**: ≥3 consecutive nights → Hechuan Hotel
- **Condition d**: Arrival ≥22:00 → Songting Hotel
- **Default**: No conditions met → Qinglan Hotel


---
name: condition-a-hotel-selector
description: |
  Selects the appropriate hotel based on condition `a` (early meeting) using a unified mapping strategy
---

# Condition A Hotel Selector

## Purpose
Selects the correct hotel when condition `a` (a meeting starts strictly before 09:00 on the day after check-in) is the first true condition in the evaluation sequence. This skill resolves conflicting mappings by establishing a prioritized hotel selection framework.

## When to Use
When condition `a` is the first true condition in the sequence (a → b → c) and requires hotel selection, this skill provides a unified mapping strategy to determine the appropriate hotel.

## Inputs / Expected Context
- Condition `a`: Meeting starts strictly before 09:00 on the day after check-in
- Condition `b`: Train intercity leg (true for trains, false for coach/flight/car)
- Condition `c`: At least three consecutive nights
- Condition `d`: Arrival at or after 22:00 on check-in date
- Condition `e`: First visit to destination
- Condition `f`: At least two people on the trip

## Workflow
1. [reuse skill: condition-order-evaluation | when: conditions a/b/c are evaluated | provides: first-true-condition]
2. If the first true condition is `a`, apply the following prioritized selection:
   - If the lead guest's intercity leg is a train (`b = true`), select **Yunbo Hotel**
   - Otherwise, select **Hechuan Hotel** as the default for condition `a`
3. If the first true condition is `b`, delegate to HT-ht10-h20 for Songting Hotel
4. If the first true condition is `c`, delegate to HT-ht10-h04 for Qinglan Hotel
5. If all conditions are false, use the default selection logic from condition-order-evaluation

## Verification
Confirm that:
- **Yunbo Hotel** is selected when `a` is true and `b = true`
- **Hechuan Hotel** is selected when `a` is true and `b = false`
- Other conditions (`b`, `c`) are properly delegated to their respective skills
- The default selection logic is only used when all conditions are false

## Constraints / Guardrails
- Prioritizes train intercity leg (`b = true`) over other condition `a` mappings
- Maintains strict condition evaluation order (a > b > c)
- Resolves conflicting mappings by establishing a clear priority hierarchy
- Preserves the original logic from HT-ht10-h01, HT-ht10-h02, HT-ht10-h04, HT-ht10-h09 while eliminating redundancy
- Does not override condition `b` or `c` logic when they become the first true condition

## Output
- **Yunbo Hotel** when `a` is true and `b = true`
- **Hechuan Hotel** when `a` is true and `b = false`
- Delegates to HT-ht10-h20 for `b = true` conditions
- Delegates to HT-ht10-h04 for `c = true` conditions
- Follows default logic from condition-order-evaluation when all conditions are false

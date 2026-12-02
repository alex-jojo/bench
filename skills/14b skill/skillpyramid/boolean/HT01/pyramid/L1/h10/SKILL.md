---
name: ht-ht01-h10
description: |
  Selects Hechuan Hotel when the first true condition is d (arrival ≥22:00), using a delegated condition evaluation.
---

# Hotel Selection for Late Arrival

## Purpose
Select Hechuan Hotel if the first true condition from the evaluation is **d** (arrival ≥22:00), based on condition evaluation.

## When to Use
When the lead guest's itinerary includes a late-night arrival (≥22:00) on the check-in date, and this is the first true condition in priority order.

## Inputs / Expected Context
- Business trip itinerary with all six facts (a-f) explicitly defined
- The four available hotel options (Songting, Yunbo, Hechuan, Qinglan)
- [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]

## Workflow
1. [reuse skill: evaluate-conditions-for-hotel-selection | when: condition evaluation needed | provides: first true condition]
2. If the first true condition is **d** (arrival ≥22:00), select **Hechuan Hotel**.
3. Otherwise, apply other hotel selection rules based on the first true condition from the shared evaluation.

## Verification
- Confirm the shared skill returns the first true condition in order (a > d > e > c > b > f)
- Validate that **Hechuan Hotel** is selected only when **d** is the first true condition
- Ensure no conditions are skipped or reordered in evaluation

## Constraints / Guardrails
- Only applies when **d** is the first true condition
- Requires explicit definition of all six facts (a-f)
- Does not handle hotel selection for other condition combinations

## Output
**Hechuan Hotel** if the first true condition is **d**; otherwise, the hotel selected based on the first true condition from the shared evaluation.

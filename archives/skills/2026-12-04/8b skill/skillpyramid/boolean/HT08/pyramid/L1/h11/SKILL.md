---
name: HT-ht08-h11
description: |
  Selects hotel based on condition b (train arrival) with integration of condition-a logic via reuse
---

# Condition B Hotel Selector with Condition A Integration

## Purpose
Determines the correct hotel when condition `b` (train arrival) is true, while integrating condition `a` logic for prioritization in the evaluation sequence.

## When to Use
- When condition `b` is true (lead guest arrives by train)
- When evaluating hotel selection in the order of conditions `a → b → c`
- When condition `a` may override `b` if true and evaluated first

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Access to the `condition-a-hotel-selector` skill for condition `a` prioritization

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition `a` is true | provides: hotel selection for condition `a`]
2. If condition `a` is true and evaluated first, defer to its hotel selection (Songting, Qinglan, Hechuan)
3. If condition `a` is false or not the first true condition, check if condition `b` is true (train arrival)
4. If `b` is true, select **Hechuan Hotel** as the required hotel
5. If `b` is false, proceed to evaluate condition `c` (three consecutive nights)
6. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected based on the first true condition in the evaluation sequence
- Validate that `condition-a-hotel-selector` is properly referenced for condition `a` prioritization

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Requires integration with `condition-a-hotel-selector` for accurate prioritization

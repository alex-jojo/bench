---
name: HT-ht08-h07
description: |
  Selects the appropriate hotel based on condition evaluation order and prioritized conditions
---

# Hotel Selector for Condition C and E

## Purpose
Determines the correct hotel when condition `c` (three consecutive nights) or `e` (first visit) is true, prioritizing condition `c` over `e` in the evaluation sequence.

## When to Use
- When evaluating hotel selection in the order of conditions `a → b → c → e`
- When condition `c` is true and condition `e` is also true but does not override `c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, `c`, and `e` in sequence
- Confirmation that `c` is the first true condition in the evaluation order (unless overridden by `a` or `b`)
- Access to the `condition-a-hotel-selector` skill for condition `a` checks

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition `a` is true | provides: hotel selection for condition `a`]
2. If condition `a` is false, check if condition `b` is true (train arrival):
   - [reuse skill: condition-b-hotel-selector | when: condition `b` is true | provides: hotel selection for condition `b`]
3. If conditions `a` and `b` are false, check if condition `c` (three consecutive nights) is true:
   - If true, select **Hechuan Hotel** (condition `c` takes priority)
4. If condition `c` is false but condition `e` (first visit) is true:
   - Select **Hechuan Hotel** as the default for first-time visitors
5. If all conditions are false, use the default hotel (Hechuan) via [reuse skill: DefaultHotelSelector | when: all conditions false | provides: fallback hotel selection]

## Verification
- Confirm the submitted label matches the hotel selected based on the first true condition in the evaluation sequence
- Validate that condition `c` is prioritized over `e` when both are true
- Ensure `condition-a-hotel-selector` is used when condition `a` is true

## Constraints / Guardrails
- Cannot override condition `c` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c → e`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence

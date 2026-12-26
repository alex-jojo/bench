---
name: HT-ht08-h08
description: |
  Selects the appropriate hotel based on condition a (meeting before 09:00) with reuse of merged logic
---

# HT-ht08-h08 Hotel Selector

## Purpose
Determines the correct hotel when condition `a` (meeting before 09:00) is true, leveraging merged logic for consistent selection.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- When evaluating hotel selection in the order of conditions `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. [reuse skill: condition-a-hotel-selector | when: `a` is true | provides: hotel selection for condition `a`]
3. If `a` is false, proceed to evaluate condition `b` (train arrival) next
4. If `b` is false, evaluate condition `c` (three consecutive nights)
5. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected by `condition-a-hotel-selector` when `a` is true
- Validate that `a` is evaluated before other conditions in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence

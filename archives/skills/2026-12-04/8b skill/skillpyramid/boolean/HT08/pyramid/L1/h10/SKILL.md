---
name: HT-ht08-h10
description: |
  Selects the appropriate hotel based on condition c (three consecutive nights) and delegates to condition-a-hotel-selector when condition a is true
---

# HT-ht08-h10 Hotel Selector

## Purpose
Determines the correct hotel when condition `c` (three consecutive nights) is true, or delegates to the condition-a-hotel-selector if condition `a` is true.

## When to Use
- When evaluating hotel selection with conditions `a → b → c`
- When condition `c` is true or condition `a` is true and requires prioritization

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` or `c` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
   - If true, [reuse skill: condition-a-hotel-selector | when: condition a is true | provides: hotel selection based on a]
2. If condition `a` is false, check if condition `c` (three consecutive nights) is true
   - If true, select **Hechuan Hotel**
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected based on the first true condition
- Validate that condition `a` is evaluated before `c` in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence

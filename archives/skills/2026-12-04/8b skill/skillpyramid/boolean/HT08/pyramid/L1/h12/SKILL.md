---
name: HT-ht08-h12
description: |
  Selects hotel when condition `c` (three consecutive nights) is true, leveraging shared logic from condition `a` for consistent evaluation
---

# HT-ht08-h12 Hotel Selector

## Purpose
Selects the appropriate hotel when condition `c` (three consecutive nights) is true, leveraging shared logic from condition `a` for consistent evaluation.

## When to Use
- When condition `c` is true (trip spans at least three consecutive nights)
- As part of a sequential condition evaluation (`a → b → c`)

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `c` is the first true condition in the evaluation order
- Access to condition-a hotel selection logic

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition `a` is true | provides: hotel selection for condition `a`]
2. If `a` is false, check condition `b` (train arrival) using condition-b logic
3. If `b` is false, confirm `c` is true (three consecutive nights)
4. Exclude Qinglan Hotel as confirmed by historical feedback
5. Select from remaining options: Songting, Hechuan, or Yunbo based on additional criteria
6. If all conditions are false, use default hotel (Hechuan)

## Verification
- Confirm the hotel selection excludes Qinglan when `c` is true
- Validate that condition-a logic is properly reused for consistent evaluation
- Ensure default hotel is only used when all conditions are false

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly true
- Must respect evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Excludes Qinglan Hotel when condition `c` is true based on historical feedback

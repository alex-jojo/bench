---
name: HT-ht08-h20
description: |
  Selects hotel based on condition evaluation order, prioritizing condition a before condition b
---

# Hotel Selector with Condition Priority

## Purpose
Determines the correct hotel by evaluating conditions in sequence (a → b → c), with special handling for train arrivals (condition `b` = true).

## When to Use
- When evaluating hotel selection with condition priority (a → b → c)
- When the lead guest arrives via train (condition `b` = true) and condition `a` is false

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that condition `a` is false when using this skill
- Knowledge of the lead guest's intercity travel method (train or other)

## Workflow
1. [reuse skill: condition-a-hotel-selector | when: condition a is true | provides: hotel selection based on condition a]
2. If condition `a` is false, check if the lead guest arrived via train (condition `b` = true):
   - If true, select hotel from options excluding Hechuan Hotel (Songting, Yunbo, Qinglan)
   - If false, proceed to evaluate condition `c` (three consecutive nights)
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected based on the first true condition in the evaluation sequence
- Validate that condition `a` is checked before condition `b` in the workflow

## Constraints / Guardrails
- Cannot override condition `a` logic if it is explicitly true
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence, with train arrivals excluding Hechuan Hotel

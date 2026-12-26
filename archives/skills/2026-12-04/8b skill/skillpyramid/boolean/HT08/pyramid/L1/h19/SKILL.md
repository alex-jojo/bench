---
name: HT-ht08-h19
description: |
  Selects hotel based on condition a with reuse of condition-a-hotel-selector for prioritization logic
---

# HT-ht08-h19 Hotel Selector

## Purpose
Determines hotel selection when condition `a` (meeting before 09:00) is true by reusing the canonical condition-a-hotel-selector skill for prioritization logic.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the prioritized condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. [reuse skill: condition-a-hotel-selector | when: `a = true` | provides: hotel selection for condition `a`]
3. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected by condition-a-hotel-selector when `a = true`
- Validate that `a` is evaluated before other conditions in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Delegates hotel prioritization logic to condition-a-hotel-selector to maintain atomicity

## Output
- Hotel selection based on the first true condition in the evaluation sequence

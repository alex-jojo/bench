---
name: HT-ht08-h09
description: |
  Delegates hotel selection for condition `a` to the canonical condition-specific selector
---

# HT-ht08-h09 Hotel Selector

## Purpose
Delegates hotel selection when condition `a` (meeting before 09:00) is true, using the canonical condition-specific selector.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the prioritized condition evaluation sequence (`a → b → c`)

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. If true, trigger the canonical condition-specific selector:
   ```text
   [reuse skill: condition-a-hotel-selector | when: a is true | provides: hotel selection for condition a]
   ```
3. If all conditions are false, use the default hotel selector (Hechuan)

## Verification
- Confirm the submitted label matches the hotel selected by the canonical condition-specific selector
- Validate that `a` is evaluated before other conditions in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false
- Cannot include condition-specific overrides (e.g., train arrival exclusions) that would conflict with the shared skill's atomicity

## Output
- Hotel selection based on the first true condition in the evaluation sequence, determined by the canonical condition-specific selector

---
name: HT-ht08-h15
description: |
  Selects Songting Hotel via condition-a-hotel-selector for condition `a` evaluation
---

# HT-ht08-h15: Condition A Hotel Selector (Songting Case)

## Purpose
Selects Songting Hotel through the standardized condition-a-hotel-selector skill when condition `a` (meeting before 09:00) is true.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the prioritized condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. [reuse skill: condition-a-hotel-selector | when: condition a is true | provides: hotel selection for condition a]
3. Confirm Songting Hotel is selected as the fallback option when `a` is the first true condition

## Verification
- Confirm the submitted label matches Songting Hotel for this specific scenario
- Validate that `a` is evaluated before other conditions in the sequence

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence

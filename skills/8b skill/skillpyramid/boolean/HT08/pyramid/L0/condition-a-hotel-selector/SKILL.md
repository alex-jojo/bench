---
name: condition-a-hotel-selector
description: |
  Selects hotels based on condition `a` (meeting before 09:00) with strict evaluation order and default fallback
---

# Condition A Hotel Selector

## Purpose
Determines hotel selection when condition `a` (meeting before 09:00) is true, enforcing evaluation order and default fallback logic.

## When to Use
- When condition `a` is strictly true (meeting starts before 09:00 on the day after check-in)
- As part of the prioritized condition evaluation sequence `a → b → c`

## Inputs / Expected Context
- Evaluation of conditions `a`, `b`, and `c` in sequence
- Confirmation that `a` is the first true condition in the evaluation order

## Workflow
1. Check if condition `a` is true (meeting before 09:00)
2. If true, select from hotels mapped to `a` (Songting, Qinglan, Hechuan) based on priority
3. If `a` is overridden by a later condition (e.g., `b` or `c`), defer to those conditions
4. If all conditions are false, use the default hotel (Hechuan)

## Verification
- Confirm hotel selection aligns with condition `a` prioritization
- Validate evaluation order (`a → b → c`) is respected
- Ensure default hotel (Hechuan) is used when all conditions are false

## Constraints / Guardrails
- Cannot override condition `a` if it is explicitly the first true condition
- Must respect the evaluation order (`a → b → c`) when determining the correct hotel
- Default hotel (Hechuan) is only used when all conditions are false

## Output
- Hotel selection based on the first true condition in the evaluation sequence

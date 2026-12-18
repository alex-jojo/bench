---
name: ht-ht09-h20
description: |
  Selects Hechuan Hotel when condition `d` is true, leveraging shared condition evaluation logic.
---

# Hechuan Hotel Selector

## Purpose
Selects **Hechuan Hotel** when condition `d` is true, leveraging shared condition evaluation logic.

## When to Use
When evaluating hotel selection for an arrival at or after 22:00 on the check-in date.

## Inputs / Expected Context
- Conditions `a`, `b`, `c`, `d`, `e`, `f` (boolean flags)
- Hotel mapping rules for conditions

## Workflow
1. [reuse skill: condition-to-hotel-selector | when: conditions a, b, c | provides: sequential condition evaluation]
2. If condition `d` is true, select **Hechuan Hotel**.
3. If `d` is false, follow the shared logic's default behavior.

## Verification
Confirm selection matches `d` truth value or follows shared logic's default when `d` is false.

## Constraints / Guardrails
- Must be used in conjunction with full condition set (a, b, c, d, e, f)
- Only applies when `d` is the first true condition in evaluation order
- Preserves shared logic's constraint of evaluating a → b → c before `d`

## Output
**Hechuan Hotel** if `d` is true; otherwise, result from shared logic's default behavior

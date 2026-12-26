---
name: HT-ht09-h20
description: |
  **Skill:** Select Hechuan Hotel when condition d (arrival after 22:00) is the first true condition.
---

# Hotel Selection Based on Condition d

## Purpose
Select **Hechuan Hotel** when the first true condition in the evaluation sequence is **d** (arrival at or after 22:00 on check-in date).

## When to Use
When the lead guest arrives at or after 22:00 on the check-in date (d = true), and no earlier conditions (a, e AND d, b, c) are true.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence [a, e AND d, b, c, default]

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: conditions a-f are available | provides: first true condition identifier]
2. If the result is **d**, select **Hechuan Hotel**
3. If any earlier condition (a, e AND d, b, c) is true, use the corresponding hotel rule instead

## Verification
Confirm that the shared skill identifies **d** as the first true condition, and that **Hechuan Hotel** is selected when this occurs.

## Constraints / Guardrails
- Only applies when **d** is the first true condition
- Requires all conditions (a-f) to be evaluated in the correct order
- Does not override hotel rules for other conditions

## Output
**Hechuan Hotel** when condition **d** is the first true condition in the evaluation sequence

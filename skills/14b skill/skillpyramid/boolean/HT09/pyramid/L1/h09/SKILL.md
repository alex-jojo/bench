---
name: HT-ht09-h09
description: |
  **Skill:** Select Hechuan Hotel when condition b (train arrival) is the first true condition in the evaluation sequence.
---

# Hotel Selection Based on Condition b

## Purpose
Select **Hechuan Hotel** when the first true condition in the ordered sequence is **b** (train arrival).

## When to Use
When the evaluation of conditions a, e AND d, b, c, etc. identifies **b** as the first true condition.

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence of conditions
- [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation | provides: first true condition identifier]

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation | provides: first true condition identifier]
2. If the result is **b** (train arrival), select **Hechuan Hotel**

## Verification
Confirm that **Hechuan Hotel** is selected only when **b** is the first true condition in the evaluation sequence.

## Constraints / Guardrails
- Does not override hotel selection for other conditions
- Requires complete condition set (a-f) to be available

## Output
**Hechuan Hotel** when condition **b** is the first true condition

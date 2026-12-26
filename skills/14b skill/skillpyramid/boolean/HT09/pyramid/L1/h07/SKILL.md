---
name: HT-ht09-h07
description: |
  **Skill:** [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
---

# Hotel Selection Based on Condition a

## Purpose
Select **Yunbo Hotel** when condition **a** (meeting starts before 09:00 on the day after check-in) is the first true condition in the ordered sequence.

## When to Use
When evaluating hotel selection rules and condition **a** is the first true condition in the sequence [a, e AND d, b, c, default].

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence of conditions
- Hotel selection rules mapped to conditions

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: condition evaluation needed | provides: first true condition identifier]
2. If the first true condition is **a**, select **Yunbo Hotel**
3. If the first true condition is **e AND d**, **b**, **c**, or the default, delegate to other skills for hotel selection

## Verification
Confirm that the first true condition is **a** and that **Yunbo Hotel** is selected accordingly. Verify that the evaluation sequence [a, e AND d, b, c, default] is strictly followed.

## Constraints / Guardrails
- Only applies when condition **a** is the first true condition
- Requires complete condition set (a-f) to be available
- Does not handle hotel selection for other conditions

## Output
**Yunbo Hotel** when condition **a** is the first true condition in the sequence

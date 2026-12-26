---
name: HT-ht09-h19
description: |
  **Skill:**
---

# Hotel Selection for Condition C

## Purpose
Select **Yunbo Hotel** when the first true condition in the evaluation sequence is condition c (booking covers ≥3 consecutive nights).

## When to Use
When the shared condition evaluation identifies condition c as the first true rule in the sequence [a, e AND d, b, c, default].

## Inputs / Expected Context
- Task state with boolean values for conditions a, b, c, d, e, f
- Ordered evaluation sequence of conditions
- Hotel selection rules mapped to conditions

## Workflow
1. [reuse skill: evaluate-first-true-condition-for-hotel-selection | when: evaluating conditions | provides: first true condition identifier]
2. If the result is "c", select **Yunbo Hotel**
3. Otherwise, apply the hotel selection rule corresponding to the identified condition

## Verification
Confirm that the shared evaluation skill correctly identifies condition c as the first true rule, and that Yunbo Hotel is selected accordingly.

## Constraints / Guardrails
- Only applies when condition c is the first true in the sequence
- Does not override other conditions that might be evaluated earlier
- Requires complete condition set (a-f) to be available

## Output
**Yunbo Hotel** when condition c is the first true in the evaluation sequence

---
name: mx-mx12-h15
description: |
  Applies default P3 priority when conditions a, b, c are false, delegating condition evaluation to a shared skill
---

# MX-mx12-h15 Priority Evaluation

## Purpose
Assigns default P3 priority when no service failure, business impact, or workaround absence is detected, using a shared condition evaluation skill.

## When to Use
When evaluating email priority and all conditions a, b, c are false. Delegates condition checking to a shared skill.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated (not used here)
- e: Executive sender (not used here)
- f: Urgent request (not used here)

## Workflow
1. [reuse skill: evaluate-condition-1 | when: conditions a, b, c | provides: P0 determination]
2. If evaluate-condition-1 returns P0, use that priority
3. If evaluate-condition-1 returns false, apply default P3 priority
4. Note: Deadline (d), executive (e), and urgent request (f) factors are not used here as they are outside the first three conditions

## Verification
Confirm P3 is assigned when all conditions a, b, c are false. Ensure no priority is set when conditions are met.

## Constraints / Guardrails
- Only evaluates conditions a, b, c
- Does not account for deadlines, executives, or urgent requests
- Must be used after condition 1 evaluation

## Output
P3 if conditions a, b, c are all false; otherwise, use result from evaluate-condition-1

---
name: priority-assignment-by-condition-order
description: |
  Abstract skill for determining email priority based on ordered condition evaluation
---

# Priority Assignment by Condition Order

## Purpose
Determine email priority (P0-P3) by evaluating conditions in sequence according to organizational policy.

## When to Use
When assessing email urgency based on service failure, customer impact, deadlines, executive senders, and urgent requests.

## Inputs / Expected Context
- Email content with facts a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request)
- Organizational priority policy with ordered condition precedence

## Workflow
1. **Evaluate Condition 1**: If **a (service failure)** is true → Assign **P0**
2. **Evaluate Condition 2**: If **(d OR e OR f)** is true → Assign **P1**
3. **Evaluate Condition 3**: If **(b AND c)** is true → Assign **P2**
4. **Default**: If all conditions are false → Assign **P3**

## Verification
Confirm priority matches the first true condition in the ordered evaluation sequence. Validate that higher-priority conditions override lower ones.

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a > d/e/f > b/c)
- Explicit urgent requests (f) and deadlines (d) are separate factors
- Executive status (e) alone does not override service failures (a)

## Output
Priority level (P0, P1, P2, or P3) based on condition evaluation

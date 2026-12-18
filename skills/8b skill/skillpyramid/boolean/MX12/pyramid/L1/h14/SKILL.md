---
name: mx-mx12-h14
description: |
  Prioritizes emails by first evaluating the shared P0 condition through evaluate-condition-1, then applying secondary factors for P1/P2.
---

# MX-mx12-h14: Priority Assignment with Condition Evaluation

## Purpose
Determines email priority by first evaluating the shared condition (a AND b) OR c for P0, then applying additional factors like deadlines and sender status.

## When to Use
When prioritizing emails under the policy's condition hierarchy. This skill delegates to a shared condition evaluation skill first.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline specified
- e: Sender is executive
- f: Explicit urgent request

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 trigger]
2. If P0 is triggered, assign P0 priority
3. If not, check for:
   - d (deadline) with <24 hours → P1
   - e (executive sender) → P1
   - f (urgent request) → P1
   - Default to P2 if none apply

## Verification
Confirm P0 is assigned when (a AND b) OR c is true. Validate P1/P2 assignments for deadlines, executives, or urgent requests when condition 1 fails.

## Constraints / Guardrails
- Must first evaluate the shared condition (a AND b) OR c using evaluate-condition-1
- Deadline (d) and executive (e) factors are secondary to condition 1
- Does not override P0 when condition 1 is explicitly met
- Requires explicit deadline timing for P1 escalation

## Output
P0 if condition 1 is met; otherwise P1/P2 based on secondary factors

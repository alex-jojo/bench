---
name: mx-mx12-h20
description: |
  Determines email priority by first checking condition 1 ((a AND b) OR c) for P0 using a shared operation, then condition 2 (b AND NOT c) for P1, overriding deadlines or urgent requests when applicable.
---

# MX-mx12-h20 Priority Evaluation

## Purpose
Evaluates email priority by first checking condition 1 ((a AND b) OR c) for P0 using a shared operation, then applies its own condition 2 logic to determine P1 or lower priorities.

## When to Use
When evaluating email priority under the policy's condition hierarchy. This skill delegates condition 1 evaluation to a shared operation, then applies its own condition 2 logic.

## Inputs / Expected Context
- a: Service failure reported
- b: Customer's business is affected
- c: No workaround available
- d: Deadline stated
- e: Sender is executive
- f: Urgent/immediate action requested

## Workflow
1. [reuse skill: evaluate-condition-1 | when: (a AND b) OR c | provides: P0 trigger]
2. If condition 1 is met, assign **P0** and stop evaluation
3. If condition 1 is not met, check if (b AND NOT c) is true (customer impact with workaround available)
4. If condition 2 is met, assign **P1** and override deadlines (d) or urgent requests (f)
5. If neither condition is met, check for deadline (d) or urgent request (f) to determine final priority

## Verification
Confirm P0 is assigned when (a AND b) OR c is true via the shared operation. Confirm P1 is assigned when (b AND NOT c) is true regardless of d or f. Ensure lower priorities are applied when all conditions are false.

## Constraints / Guardrails
- Condition 1 must be checked first in the priority hierarchy using the shared operation
- Condition 2 overrides deadlines (d) and urgent requests (f) when met
- Does not account for executive senders (e) unless condition 2 is met
- Only applies when no workaround (c) is explicitly stated

## Output
P0 if (a AND b) OR c is true; P1 if (b AND NOT c) is true; otherwise, evaluate remaining conditions

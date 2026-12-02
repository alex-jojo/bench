---
name: mx-mx06-h02
description: |
  Determines email priority using condition-evaluation-logic for priority calculation
---

# Email Priority Determination

## Purpose
Identifies the priority level (P0-P3) for an email based on organizational policy using condition-evaluation-logic

## When to Use
- When assessing email urgency according to priority rules
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: email conditions are present | provides: priority determination]
1. Evaluate conditions using the shared priority logic
2. Return the determined priority level (P0-P3)

## Verification
- Confirm priority level matches the first true condition from the shared logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Delegates condition evaluation to condition-evaluation-logic
- Maintains strict condition evaluation order
- Preserves priority mapping: P0 > P1 > P2 > P3
- Only uses the shared skill's defined conditions (a-f)

## Output
- Priority level (P0-P3) based on first true condition

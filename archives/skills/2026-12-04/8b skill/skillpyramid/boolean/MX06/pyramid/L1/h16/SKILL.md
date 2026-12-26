---
name: mx-mx06-h16
description: |
  Determines email priority by reusing condition evaluation logic
---

# Email Priority Determination

## Purpose
Identifies the priority level (P0-P3) for an email based on organizational policy using shared condition evaluation logic

## When to Use
- When assessing email urgency according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: priority level]
1. Evaluate conditions using shared logic from condition-evaluation-logic
2. Return determined priority level based on first true condition's mapping

## Verification
- Confirm priority level matches shared condition evaluation logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use shared condition evaluation logic from condition-evaluation-logic
- Conditions must be evaluated in strict order
- Priority mapping: P0 > P1 > P2 > P3
- Only applicable when conditions a-f are present

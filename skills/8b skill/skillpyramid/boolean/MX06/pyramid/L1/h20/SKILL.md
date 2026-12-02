---
name: mx-mx06-h20
description: |
  Determines email priority using shared condition-evaluation logic for priority determination
---

# Email Priority Determination

## Purpose
Identifies the priority level (P0-P3) for an email based on organizational policies using shared condition evaluation logic

## When to Use
- When assessing email urgency according to organizational priority rules
- When evaluating service failures, customer impact, and urgent requests

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: priority evaluation | provides: sequential condition checking]

1. Evaluate conditions using the shared priority logic
2. Return the determined priority level (P0-P3)

## Verification
- Confirm priority level matches the first true condition from the shared logic
- Validate that conditions are evaluated in sequence as defined
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use the shared condition-evaluation-logic skill for logic
- Conditions must be evaluated in the order defined in the shared skill
- Priority mapping follows the shared skill's P0 > P1 > P2 > P3 hierarchy
- Retains instance-specific context for condition evaluation

## Output
- Priority level (P0-P3) based on first true condition

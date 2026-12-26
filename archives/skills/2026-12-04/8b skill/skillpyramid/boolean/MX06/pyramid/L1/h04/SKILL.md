---
name: mx-mx06-h04
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Determination

## Purpose
Identifies the priority level (P0-P3) for an email based on organizational policy

## When to Use
- When evaluating email urgency according to priority rules
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
1. [reuse skill: condition-evaluation-logic | when: priority evaluation | provides: P0-P3 mapping]
2. Return the priority level determined by the shared condition evaluation logic

## Verification
- Confirm priority level matches the first true condition from the shared evaluation
- Validate that conditions are evaluated in sequence as defined in the shared skill
- Ensure the priority mapping follows P0 > P1 > P2 > P3 hierarchy

## Constraints / Guardrails
- Must use the shared condition evaluation logic from condition-evaluation-logic
- Cannot implement custom condition checking logic
- Priority mapping must follow the defined hierarchy
- Inputs must be provided in the expected format

## Output
- Priority level (P0-P3) based on first true condition

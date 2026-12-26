---
name: mx-mx06-h08
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Determination

## Purpose
Assigns email priority (P0-P3) using standardized condition evaluation logic

## When to Use
- When determining priority for service-related emails
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: priority evaluation | provides: priority assignment]

## Verification
- Confirm priority level matches condition evaluation results
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use shared condition evaluation logic
- Conditions must be evaluated in strict order
- Priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition

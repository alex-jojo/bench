---
name: mx-mx06-h09
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Determination

## Purpose
Assigns priority (P0-P3) to emails based on service failure, customer impact, and urgent request conditions

## When to Use
- When evaluating email priority according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
1. [reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: priority determination]
2. Use the result from the condition-evaluation-logic skill to determine the priority

## Verification
- Confirm priority level matches first true condition
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order
- Each condition uses unique facts from a-f
- Default P3 only applies when all conditions are false
- Priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition

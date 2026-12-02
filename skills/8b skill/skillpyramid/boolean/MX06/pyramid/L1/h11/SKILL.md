---
name: mx-mx06-h11
description: |
  Determines email priority using shared condition evaluation logic
---

# Email Priority Determination

## Purpose
Identifies email priority (P0-P3) by evaluating service failure, business impact, and urgent request conditions using shared logic

## When to Use
- When determining priority for emails with explicit urgency
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
1. [reuse skill: condition-evaluation-logic | when: conditions a-f are present | provides: priority calculation]

## Verification
- Confirm priority level matches output from shared logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Conditions must follow strict evaluation order from shared logic
- Priority mapping: P0 > P1 > P2 > P3
- Explicit urgency (f) triggers P1 unless overridden by higher-priority conditions

## Output
- Priority level (P0-P3) based on condition evaluation

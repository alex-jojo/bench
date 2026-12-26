---
name: mx-mx06-h12
description: |
  Determines email priority by reusing condition evaluation logic from shared skill
---

# Email Priority Determination

## Purpose
Evaluates email priority using shared condition-checking logic to determine P0-P3 based on service failure, customer impact, and urgent requests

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
[reuse skill: condition-evaluation-logic | when: email conditions are present | provides: priority determination]

## Verification
- Confirm priority level matches first true condition from condition-evaluation-logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use the shared condition-evaluation-logic skill for priority calculation
- Maintains original context about service failure (a) and deadline (d) as input factors
- Preserves the original trajectory ID H12

## Output
- Priority level (P0-P3) based on first true condition

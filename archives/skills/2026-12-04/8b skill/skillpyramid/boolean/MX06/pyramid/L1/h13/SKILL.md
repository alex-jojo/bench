---
name: mx-mx06-h13
description: |
  Prioritizes emails based on urgency and impact using shared condition evaluation logic
---

# Email Priority Evaluation

## Purpose
Determines email priority (P0-P3) by reusing shared condition evaluation logic to assess urgency and impact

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
[reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: sequential condition checking]

## Verification
- Confirm priority level matches first true condition from shared logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order as defined in shared skill
- Priority mapping: P0 > P1 > P2 > P3
- No additional logic beyond shared condition evaluation

## Output
- Priority level (P0-P3) based on first true condition

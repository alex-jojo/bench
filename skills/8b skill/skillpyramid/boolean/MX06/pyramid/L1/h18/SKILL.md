---
name: mx-mx06-h18
description: |
  Determines email priority by reusing condition-evaluation-logic for standardized condition checking
---

# Email Priority Determination

## Purpose
Identifies the appropriate priority level (P0-P3) for an email by reusing standardized condition evaluation logic

## When to Use
- When assessing email urgency according to organizational priority rules
- When evaluating emails from executives (e) with deadlines (d) or urgent requests (f)

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: condition-based prioritization]

## Verification
- Confirm priority level matches the first true condition from condition-evaluation-logic
- Validate that conditions are evaluated in sequence as defined
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use condition-evaluation-logic for priority determination
- Cannot reimplement condition evaluation logic
- Preserves original skill's context about executive urgency and deadlines

## Output
- Priority level (P0-P3) based on first true condition

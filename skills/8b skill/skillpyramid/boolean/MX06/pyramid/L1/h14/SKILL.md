---
name: mx-mx06-h14
description: |
  Determines email priority using standardized condition evaluation logic from condition-evaluation-logic
---

# Email Priority Determination

## Purpose
Assigns email priority (P0-P3) using the organization's standardized condition evaluation framework

## When to Use
- When determining email priority according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: priority evaluation needed | provides: standardized priority determination]

## Verification
- Confirm priority level matches first true condition from condition-evaluation-logic
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use the standardized condition-evaluation-logic skill for priority determination
- Maintains original task-specific context while reusing shared logic
- Preserves priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition

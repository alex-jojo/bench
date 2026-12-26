---
name: mx-mx06-h07
description: |
  Determines email priority by reusing standardized condition evaluation logic
---

# Email Priority Determination

## Purpose
Evaluates email priority (P0-P3) by reusing standardized condition evaluation logic from condition-evaluation-logic

## When to Use
- When determining priority for emails according to organizational policy
- When conditions a (service failure), b (customer impact), c (no workaround), d (deadline), e (executive), f (urgent request) are present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: priority conditions are present | provides: standardized priority determination]

## Verification
- Confirm priority level matches output of condition-evaluation-logic
- Validate that conditions are evaluated in sequence as defined by the referenced skill
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use condition-evaluation-logic for priority determination
- Conditions must be evaluated in the order defined by the referenced skill
- Priority mapping follows the pattern: P0 > P1 > P2 > P3

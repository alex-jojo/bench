---
name: mx-mx06-h06
description: |
  Determines email priority using condition-evaluation-logic for standardized prioritization
---

# Email Priority Determination

## Purpose
Identifies email priority (P0-P3) by leveraging standardized condition evaluation logic

## When to Use
- When assessing email urgency according to organizational policy
- When evaluating service failures, executive senders, or urgent requests

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: priority evaluation | provides: standardized condition checking]

## Verification
- Confirm priority level matches condition-evaluation-logic's output
- Validate that conditions are evaluated in sequence
- Ensure default P3 is used when all conditions are false

## Constraints / Guardrails
- Must use condition-evaluation-logic for condition checking
- Conditions must be evaluated in strict order
- Priority mapping: P0 > P1 > P2 > P3
- Default P3 only applies when all conditions are false

---
name: mx-mx06-h01
description: |
  Determines email priority using shared condition evaluation logic with task-specific context
---

# Email Priority Determination

## Purpose
Identifies the priority level (P0-P3) of an email based on organizational policy using shared condition evaluation logic while retaining task-specific context

## When to Use
- When assessing email urgency according to organizational priority rules
- When evaluating emails with potential service failure, customer impact, or urgent requests

## Inputs / Expected Context
- Email content containing potential service failure (a), customer impact (b), deadline (d), executive sender (e), or urgent request (f)
- Task-specific context such as business impact or workaround availability

## Workflow
1. [reuse skill: condition-evaluation-logic | when: email priority evaluation | provides: standardized condition checking]
2. Use the result from condition-evaluation-logic to determine final priority level
3. If no conditions apply, default to P3

## Verification
- Confirm priority level matches the first true condition from condition-evaluation-logic
- Validate that conditions are evaluated in the correct order
- Ensure default P3 is used when no conditions apply

## Constraints / Guardrails
- Must use the shared condition-evaluation-logic skill for consistent prioritization
- Cannot override the priority determination from the shared skill
- Maintains task-specific context while using standardized evaluation
- Priority mapping: P0 > P1 > P2 > P3

## Output
- Priority level (P0-P3) based on first true condition

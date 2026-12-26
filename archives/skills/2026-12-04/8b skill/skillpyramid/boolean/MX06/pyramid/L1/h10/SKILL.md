---
name: mx-mx06-h10
description: |
  Determines email priority based on service failure conditions using shared evaluation logic
---

# Email Priority Determination

## Purpose
Identifies priority level (P0-P3) for emails reporting service failures using shared condition evaluation logic

## When to Use
- When assessing priority for emails with service failure reports
- When condition a (service failure) is present

## Inputs / Expected Context
- a: Service failure reported
- b: Customer business affected
- c: No workaround available
- d: Stated deadline
- e: Executive sender
- f: Explicit urgent request

## Workflow
[reuse skill: condition-evaluation-logic | when: service failure reported | provides: prioritization framework]
1. Delegates condition evaluation to condition-evaluation-logic skill
2. Maintains task-specific context for service failure scenarios

## Verification
- Confirm priority aligns with condition-evaluation-logic framework
- Validate service failure cases are handled through shared logic
- Ensure proper delegation to condition-evaluation-logic skill

## Constraints / Guardrails
- Must use shared condition evaluation logic from condition-evaluation-logic
- Cannot implement independent priority logic
- Maintains task-specific context for service failure scenarios
- Follows strict condition evaluation order from shared skill

## Output
- Priority level (P0-P3) based on first true condition

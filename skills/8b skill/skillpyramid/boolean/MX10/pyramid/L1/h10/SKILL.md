---
name: mx-mx10-h10
description: |
  Determines email priority by delegating to the standardized condition-evaluation-for-priority-assignment skill
---

# Email Priority Evaluation

## Purpose
Identifies email urgency by evaluating conditions through the standardized condition-evaluation-for-priority-assignment skill

## When to Use
- When assessing email priority based on structured conditions
- When prioritizing tasks according to organizational policies

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
1. [reuse skill: condition-evaluation-for-priority-assignment | when: email conditions are present | provides: structured priority evaluation]

## Verification
- Confirm priority aligns with first true condition in evaluation order
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation

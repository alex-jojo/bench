---
name: mx-mx10-h02
description: |
  Determines email priority using standardized condition evaluation
---

# MX-mx10-h02 Priority Determination

## Purpose
Assigns email priority (P0-P3) using the organization's condition evaluation framework

## When to Use
- When assessing email urgency based on structured conditions
- When prioritizing tasks according to organizational policies

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: email conditions are present | provides: priority determination]

## Verification
- Confirm priority aligns with first true condition in evaluation order
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must follow strict evaluation order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation

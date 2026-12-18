---
name: mx-mx10-h20
description: |
  Determines email priority by reusing structured condition evaluation logic from a shared skill
---

# Priority Assignment for Emails

## Purpose
Determines email priority (P0-P3) by reusing structured condition evaluation logic from a shared skill to assess urgency based on service failure, customer impact, workaround availability, deadlines, executive status, and urgent requests.

## When to Use
- When assessing email urgency based on structured conditions
- When prioritizing tasks according to organizational policies

## Inputs / Expected Context
- Email content with potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: email conditions | provides: priority level]

## Verification
- Confirm priority aligns with first true condition in evaluation order
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Conditions must be evaluated in strict order (a → b → c → d → e → f)
- Deadline (d) and urgent request (f) only override if earlier conditions are false
- Executive status (e) and urgent request (f) do not override service failure (a)

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation

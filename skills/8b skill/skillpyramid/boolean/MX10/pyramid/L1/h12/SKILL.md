---
name: mx-mx10-h12
description: |
  Determines email priority by reusing condition-evaluation-for-priority-assignment for structured condition checking
---

# MX-mx10-h12: Priority Assignment with Condition Evaluation

## Purpose
Assigns email priority (P0-P3) by delegating condition evaluation to a shared skill that follows organizational policy.

## When to Use
- When prioritizing emails based on structured condition checks
- When ensuring consistent priority assignment across different email scenarios

## Inputs / Expected Context
- Email content containing potential conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by organizational policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: email conditions are present | provides: structured priority assignment]

## Verification
- Confirm priority aligns with first true condition in the shared skill's evaluation order
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Relies on strict condition evaluation order from the shared skill
- Preserves all priority assignment rules from the original skill
- Ensures consistent priority logic across different email scenarios

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation

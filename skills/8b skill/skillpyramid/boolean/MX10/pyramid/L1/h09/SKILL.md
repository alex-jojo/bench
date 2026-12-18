---
name: mx-mx10-h09
description: |
  Assigns priority based on specific condition combinations using shared evaluation logic.
---

# MX-mx10-h09: Priority Assignment with c+d Conditions

## Purpose
Determines email priority when conditions c (no workaround) and d (deadline) are present but no higher-priority conditions are met, using shared condition evaluation logic.

## When to Use
- When evaluating emails with c and d but no other priority conditions
- When defaulting to P3 after shared condition evaluation

## Inputs / Expected Context
- Email content with conditions c (no workaround) and d (deadline)
- Priority levels (P0-P3) as defined by policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: c and d | provides: structured condition-checking]

## Verification
- Confirm priority aligns with shared skill's evaluation order
- Validate default P3 when all conditions are false

## Constraints / Guardrails
- Must use shared condition evaluation logic
- Deadline alone does not override default P3
- Only applies when c and d are explicitly present

## Output
- Priority level P3 for emails meeting c and d without higher-priority conditions

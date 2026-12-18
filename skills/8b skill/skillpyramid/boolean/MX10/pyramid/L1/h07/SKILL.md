---
name: mx-mx10-h07
description: |
  Determines email priority by delegating to the condition-evaluation-for-priority-assignment skill for structured priority assessment
---

# MX-mx10-h07

## Purpose
Assigns email priority (P0-P3) by delegating to the condition-evaluation-for-priority-assignment skill for structured priority assessment.

## When to Use
- When determining priority for emails with service failure reports
- When handling urgent requests from executives or impacted customers

## Inputs / Expected Context
- Email content containing conditions (a, b, c, d, e, f)
- Priority levels (P0-P3) as defined by organizational policy

## Workflow
[reuse skill: condition-evaluation-for-priority-assignment | when: determining email priority based on structured conditions | provides: structured priority assessment]

## Verification
- Confirm priority aligns with condition-evaluation-for-priority-assignment's defined order
- Validate P0 assignment when service failure (a) is true

## Constraints / Guardrails
- Relies on condition-evaluation-for-priority-assignment's strict condition order
- Maintains executive (e) and urgent request (f) handling from original logic
- Preserves P0 priority for service failures regardless of other conditions

## Output
- Priority level (P0, P1, P2, or P3) based on condition evaluation
